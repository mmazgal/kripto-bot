"""Gemini (Google AI Studio ücretsiz katmanı) ile analiz raporuna doğal dilde yorum.

GEMINI_API_KEY yoksa ya da istek başarısız olursa None döner; rapor kural tabanlı yorumla gider.
Yapay zekâya yalnızca botun hesapladığı göstergeler, seviyeler ve haber başlıkları verilir
(portföy/kişisel veri gönderilmez); yeni sayı uydurmaması istenir.
"""
import data  # noqa: F401  (SSL ayarları; requests'ten önce)

import logging
import os
import re
import threading
import time

import requests

import indicators as ta

log = logging.getLogger("ai")
URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
# Önce GEMINI_MODEL, sonra güncel Flash takma adı, sabit sürüm (Google'ın önerdiği), en son hafif model
MODELS = list(dict.fromkeys(m for m in (os.getenv("GEMINI_MODEL", "").strip(), "gemini-flash-latest",
                                        "gemini-3.8-flash", "gemini-flash-lite-latest") if m))
CACHE_TTL = 1800          # aynı varlık+mod için 30 dk aynı yorumu kullan (kotayı korur)
MAX_CHARS = 900           # Telegram 4096 sınırı için yorum uzunluğu üst sınırı
_cache: dict[str, tuple[float, str]] = {}
_bad_models: set[str] = set()

PROMPT = """Sen deneyimli bir teknik analistsin. Aşağıdaki veriler bir Telegram botunun hesapladığı \
teknik analiz sonuçlarıdır. Bunları bir yatırımcıya Türkçe, sade ve akıcı biçimde yorumla.

Kurallar:
- 4-6 cümle, en fazla ~700 karakter. Düz metin yaz: Markdown, madde işareti, başlık, emoji KULLANMA.
- YALNIZCA verilen sayıları kullan; yeni fiyat, hedef veya yüzde UYDURMA.
- Göstergeler arasındaki uyumu/çelişkiyi, kısa ve uzun vadeli grafiğin ilişkisini, izlenecek destek/direnci anlat.
- Haber başlıkları varsa ve fiyatı etkileyebilecek gibiyse kısaca değin; alakasızsa hiç bahsetme.
- "Al", "sat" gibi kesin tavsiye verme. Kesinlik iddia etme; bu göstergelerin geçmişte 1 haftalık \
yön isabetinin ~%50 olduğunu bil, ihtiyatlı ol.

VERİLER:
{data}"""


def _key() -> str:
    """Anahtar; kopyalarken gelen boşluk/tırnak/satır sonu temizlenir."""
    return os.getenv("GEMINI_API_KEY", "").strip().strip("\"'").strip()


def enabled() -> bool:
    return bool(_key())


def _strip_html(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


def _num(x: float) -> str:
    return f"{x:.6g}"


def _context_text(ctx: dict, extra_lines: list[str], news_titles: list[str]) -> str:
    d, w, cur = ctx["d"], ctx["w"], ctx["currency"]
    lb = ctx.get("labels") or {"main": "Günlük", "higher": "Haftalık", "h1": "1 Hafta", "h2": "1 Ay"}
    L = [f"Varlık: {ctx['name']} ({ctx['pair']}), para birimi: {cur or 'puan'}",
         f"Fiyat: {_num(ctx['price'])} ({ctx['chg']:+.2f}% {ctx['chg_label']})"]
    L += [_strip_html(x) for x in extra_lines if x]
    L.append(f"{lb['main']} grafik göstergeleri (puan -1 düşüş … +1 yükseliş):")
    for n, (s, val, txt) in d["signals"].items():
        L.append(f"- {n}: puan {s:+.2f}, değer {val}. {txt}")
    L.append(f"{lb['main']} toplam skor {d['score']:+.2f}, ADX {d['adx']:.0f}, gösterge uyumu {d['agreement']}/6")
    L.append(f"{lb['higher']} grafik skoru {w['score']:+.2f}; " +
             ", ".join(f"{n} {v[0]:+.2f}" for n, v in w["signals"].items()))
    L.append(f"Direnç: {_num(d['bb']['upper'])} (Bollinger üst), {_num(d['swing_high'])} (son 20 mum zirve)")
    L.append(f"Destek: {_num(d['bb']['lower'])} (Bollinger alt), {_num(d['swing_low'])} (son 20 mum dip)")
    L.append(f"Parabolic SAR seviyesi: {_num(d['sar'])}")
    for x in ta.divergence_text(d.get("divergences", [])):
        L.append(f"Uyumsuzluk: {x}")
    for x in ctx.get("extra_sections", []):
        if x:
            L.append(_strip_html(x))
    fw, fm = ctx["fw"], ctx["fm"]
    L.append(f"{lb['h1']} tahmini: skor {ctx['week_score']:+.2f}, merkez {_num(fw['center'])} ({fw['pct']:+.1f}%), "
             f"~%68 aralık {_num(fw['low'])} – {_num(fw['high'])}")
    L.append(f"{lb['h2']} tahmini: skor {ctx['month_score']:+.2f}, merkez {_num(fm['center'])} ({fm['pct']:+.1f}%), "
             f"~%68 aralık {_num(fm['low'])} – {_num(fm['high'])}")
    if news_titles:
        L.append("Son haber başlıkları:")
        L += [f"- {t}" for t in news_titles]
    return "\n".join(L)


def _call(model: str, prompt: str) -> str:
    for attempt in range(2):  # 500/503 (geçici yoğunluk) olursa kısa bekleyip bir kez daha dene
        r = requests.post(URL.format(model=model),
                          headers={"x-goog-api-key": _key()},
                          json={"contents": [{"parts": [{"text": prompt}]}],
                                "generationConfig": {"temperature": 0.4, "maxOutputTokens": 2048}},
                          timeout=25)
        if r.status_code not in (500, 503) or attempt:
            break
        time.sleep(2)
    if r.status_code == 404:
        _bad_models.add(model)  # model adı kalkmış/değişmiş: bir sonrakini dene
    if r.status_code >= 400:  # Google'ın açıklamasını loga taşı (anahtar yanıtta yer almaz)
        try:
            detail = r.json().get("error", {}).get("message", "")
        except ValueError:
            detail = r.text
        raise RuntimeError(f"HTTP {r.status_code}: {detail[:300]}")
    cand = (r.json().get("candidates") or [{}])[0]
    parts = (cand.get("content") or {}).get("parts") or []
    return "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()


def _clean(text: str) -> str:
    text = re.sub(r"[*_#`]+", "", text)          # olası Markdown işaretleri
    text = re.sub(r"\s*\n\s*", " ", text).strip()
    if len(text) > MAX_CHARS:                      # cümle sonunda kes
        cut = text[:MAX_CHARS]
        text = cut[: cut.rfind(".") + 1] or cut + "…"
    return text


def ask(prompt: str, max_chars: int = 1500) -> str | None:
    """Serbest istem (ör. haftalık alarm analizi); kapalıysa veya hata olursa None."""
    global last_error
    if not enabled():
        return None
    for model in MODELS:
        if model in _bad_models:
            continue
        try:
            text = re.sub(r"[*_#`]+", "", _call(model, prompt)).strip()
            if text:
                if len(text) > max_chars:
                    cut = text[:max_chars]
                    text = cut[: cut.rfind(".") + 1] or cut + "…"
                return text
        except Exception as ex:  # noqa: BLE001
            last_error = f"{model}: " + str(ex).replace(_key() or "\0", "***")
            log.warning("Gemini isteği başarısız: %s", last_error)
    return None


# ---------------- Alarm için "olası neden" ----------------
EXPLAIN_HOURS = 12        # bu kadar saatten eski haber başlıkları kullanılmaz
_explain_cache: dict[str, tuple[float, str | None]] = {}
_explain_lock = threading.Lock()
_names: dict[str, str] = {}

EXPLAIN_PROMPT = """Bir kripto/Borsa İstanbul alarm botu az önce şu alarmı gönderdi:
---
{alert}
---
Son {hours} saatteki ilgili haber başlıkları (en yeni önce):
{news}

Görev: Bu fiyat hareketinin OLASI nedenini Türkçe, en fazla 2 kısa cümleyle yaz (en fazla ~280 karakter).
Kurallar:
- YALNIZCA yukarıdaki başlıklara dayan. Hareketi açıklayan somut bir gelişme varsa onu (kaynağıyla) kısaca söyle.
- Başlıklarda açıklayıcı bir gelişme yoksa bunu açıkça söyle: "Belirgin bir haber yok" de; alarmdaki BTC satırına göre
  hareketin piyasa geneliyle birlikte mi yoksa coine özgü (teknik/likidite kaynaklı olabilir) mi göründüğünü ekle.
- Neden uydurma, kesinlik iddia etme ("olabilir" de), yatırım tavsiyesi verme, yeni sayı yazma.
- Düz metin: Markdown, emoji, başlık kullanma."""


def _strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


def _coin_name(code: str) -> str:
    """Haber araması için coinin adı (CoinGecko; bulunamazsa kod). Kalıcı önbellek."""
    if code not in _names:
        try:
            from coininfo import find_coin
            c = find_coin(code)
            _names[code] = c["name"] if c else code
        except Exception:  # noqa: BLE001
            _names[code] = code
    return _names[code]


def _alert_news(item: str, market_wide: bool) -> list[str]:
    import market
    from datetime import datetime, timezone
    if item.startswith("BIST:"):
        queries = [f"{item.split(':', 1)[1]} hisse"]
    elif item == "PIYASA":
        queries = ["kripto piyasası", "Bitcoin"]
    else:
        queries = [f"{_coin_name(item)} kripto"] + (["kripto piyasası"] if market_wide or item == "BTC" else [])
    now, out, seen = datetime.now(timezone.utc), [], set()
    for q in queries:
        for n in market.news(q, 6):
            if not n.get("date") or (now - n["date"]).total_seconds() > EXPLAIN_HOURS * 3600 or n["title"] in seen:
                continue
            seen.add(n["title"])
            hrs = (now - n["date"]).total_seconds() / 3600
            age = f"{hrs * 60:.0f} dk önce" if hrs < 1 else f"{hrs:.0f} saat önce"
            out.append(f"- {n['title']} ({n.get('source') or '?'}, {age})")
    return out[:10]


def explain_alert(msg) -> str | None:
    """Alarm mesajı için kısa 'olası neden' (haber başlıklarına dayanarak). Kapalıysa/hata olursa None.
    Aynı alarm birden çok sohbete gidiyorsa tek çağrı yapılır (kayıt numarasına göre önbellek)."""
    if not enabled():
        return None
    key = str(getattr(msg, "event_id", None) or hash(str(msg)))
    with _explain_lock:
        hit = _explain_cache.get(key)
        if hit and time.time() - hit[0] < 1800:
            return hit[1]
        text = _strip_tags(str(msg))
        alert = "\n".join(l for l in text.split("\n") if not l.startswith(("👉", "Geçmiş test", "⚡")))
        news = _alert_news(getattr(msg, "item", "") or "", "piyasa geneli" in text.lower())
        why = ask(EXPLAIN_PROMPT.format(alert=alert, hours=EXPLAIN_HOURS,
                                        news="\n".join(news) if news else "(son saatlerde ilgili haber bulunamadı)"),
                  max_chars=320)
        _explain_cache[key] = (time.time(), why)
        return why


def comment(ctx: dict, extra_lines: list[str] | None = None, news_titles: list[str] | None = None) -> str | None:
    """Analiz bağlamı için yapay zekâ yorumu; kapalıysa veya hata olursa None."""
    if not enabled():
        return None
    key = f"{ctx['item']}|{ctx.get('mode', 'normal')}"
    hit = _cache.get(key)
    if hit and time.time() - hit[0] < CACHE_TTL:
        return hit[1]
    prompt = PROMPT.format(data=_context_text(ctx, extra_lines or [], news_titles or []))
    global last_error
    for model in MODELS:  # her hatada (kota modele özel olabilir) sıradaki modeli dene
        if model in _bad_models:
            continue
        try:
            text = _clean(_call(model, prompt))
            if text:
                _cache[key] = (time.time(), text)
                last_error = None
                return text
            last_error = f"{model}: boş yanıt"
        except Exception as ex:  # noqa: BLE001
            last_error = f"{model}: " + str(ex).replace(os.environ.get("GEMINI_API_KEY", "") or "\0", "***")
        log.warning("Gemini yorumu alınamadı: %s", last_error)
    return None


last_error: str | None = None  # /yz komutu gösterir


def diagnose() -> str:
    """/yz: anahtar var mı, hangi model çalışıyor — kısa bir deneme isteğiyle (düz metin)."""
    raw = os.getenv("GEMINI_API_KEY", "")
    key = _key()
    if not key:
        return ("❌ GEMINI_API_KEY bulunamadı. Render > Environment'a ekleyip kaydettikten sonra "
                "servisin yeniden başladığından emin ol.")
    L = [f"🔑 Anahtar var ({key[:4]}…{key[-4:]}, {len(key)} karakter)"]
    if raw != key:
        L.append("ℹ️ Anahtarın başında/sonunda boşluk veya tırnak vardı; bot bunları otomatik temizliyor.")
    for model in MODELS:
        try:
            out = _call(model, "Sadece 'tamam' yaz.")
            L.append(f"✅ {model}: çalışıyor ({out[:30]!r})")
        except Exception as ex:  # noqa: BLE001
            L.append(f"❌ {model}: " + str(ex).replace(key, "***"))
    if last_error:
        L.append(f"Son analizdeki hata: {last_error}")
    return "\n".join(L)


if __name__ == "__main__":
    import sys
    from analysis import compute_item
    sys.stdout.reconfigure(encoding="utf-8")
    c = compute_item((sys.argv[1] if len(sys.argv) > 1 else "BTC").upper())
    print(_context_text(c, [], []))
    print("\n--- Yorum ---\n", comment(c) or "(GEMINI_API_KEY yok ya da hata)")
