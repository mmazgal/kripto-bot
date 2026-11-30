"""Kâhin — tahmin ligi (prototip).

Her gün sonucu gerçeğin kendisi tarafından belirlenen sorular açılır; oyuncular "EVET olma olasılığı" verir,
sonuç otomatik ölçülür, Brier skoruyla puanlanır. Analiz botu da bir oyuncudur ("botu yenebilir misin?").

Adil olsun diye: tahmin penceresi kapanınca kıyas fiyatı o anda alınır; soru "kapanıştan sonraki 24 saatte
yükselir mi?" olur (tahmin verenler sonucu görerek tahmin yapamaz).

Puan = 100 × (0.25 − (p − sonuç)²) / 0.25 → %50 = 0 (yazı-tura), %90 ve doğru = +96, %90 ve yanlış = −224.
Bu "dürüst" bir puanlama: en yüksek beklenen puanı gerçekten inandığın olasılığı söyleyerek alırsın.
"""
import data  # noqa: F401  (SSL ayarları)

import logging
from datetime import datetime, timedelta, timezone

import numpy as np

import store

log = logging.getLogger("kahin")
TR = timezone(timedelta(hours=3))
PROBS = (10, 30, 50, 70, 90)
BOT_ID, BOT_NAME = 0, "🤖 Analiz Botu"
ALTS = ("ETH", "SOL", "BNB", "XRP", "DOGE", "AVAX", "LINK")   # gün gün dönen ikinci kripto sorusu
OPEN_UNTIL = (12, 0)       # tahminler bu saatte kapanır (TSİ)
BIST_OPEN_UNTIL = (10, 0)  # BIST sorusu seans açılışında kapanır
BIST_RESOLVE = (18, 30)    # kapanış fiyatı bu saatten sonra kesinleşir
VOID_AFTER = timedelta(hours=6)   # sonuç verisi bu kadar gecikirse soru iptal (puansız)
MIN_RANKED = 3             # ortalama puan sıralamasına girmek için en az bu kadar sonuçlanmış tahmin


# ---------------- Yardımcılar ----------------
def _now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat()


def _parse(s) -> datetime:
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def points(prob: float, outcome: int) -> float:
    """Brier tabanlı puan: %50 → 0, doğru ve emin → +, yanlış ve emin → − (fazlasıyla)."""
    return round(100 * (0.25 - (prob - outcome) ** 2) / 0.25, 1)


def fmt_tr(dt: datetime) -> str:
    t = dt.astimezone(TR)
    today = datetime.now(TR).date()
    day = "bugün" if t.date() == today else "yarın" if t.date() == today + timedelta(days=1) else f"{t:%d.%m}"
    return f"{day} {t:%H:%M}"


def _label(item: str) -> str:
    return "BIST 100" if item == "BIST:XU100" else item


# ---------------- Oyuncular ----------------
def ensure_player(user_id: int, name: str, chat_id: int):
    rows = store.select("kahin_players", {"user_id": user_id})
    if rows:
        if rows[0].get("chat_id") != chat_id:
            store.update("kahin_players", {"chat_id": chat_id}, {"user_id": user_id})
        return
    store.insert("kahin_players", {"user_id": user_id, "name": name[:40], "chat_id": chat_id, "notify": True,
                                   "joined_at": _iso(_now())}, upsert=True)


def set_name(user_id: int, name: str):
    store.update("kahin_players", {"name": name[:40]}, {"user_id": user_id})


def set_notify(user_id: int, on: bool):
    store.update("kahin_players", {"notify": on}, {"user_id": user_id})


def players() -> dict[int, dict]:
    return {int(p["user_id"]): p for p in store.select("kahin_players")}


def notify_chats() -> list[int]:
    """Günlük soruların gönderileceği sohbetler (bildirimi açık oyuncuların son kullandığı sohbet)."""
    return sorted({int(p["chat_id"]) for p in store.select("kahin_players") if p.get("notify") and p.get("chat_id")})


# ---------------- Sorular ----------------
def _bot_prob(item: str) -> float:
    """Analiz botunun 'yükselir' olasılığı: kısa vade skorundan (−1…+1) → %15…%85."""
    try:
        from analysis import compute_item
        s = compute_item(item, mode="short")["week_score"]
        return float(np.clip(0.5 + 0.35 * s, 0.15, 0.85))
    except Exception as ex:  # noqa: BLE001
        log.warning("Bot olasılığı hesaplanamadı (%s): %s", item, ex)
        return 0.5


def _at(day, hm) -> datetime:
    return datetime(day.year, day.month, day.day, hm[0], hm[1], tzinfo=TR)


def create_daily() -> list[dict]:
    """Günün otomatik soruları. Aynı gün ikinci kez çağrılırsa yenisini açmaz."""
    today = datetime.now(TR).date()
    start = _at(today, (0, 0))
    existing = [q for q in store.select("kahin_questions", {"created_at": ("gte", _iso(start))})
                if q.get("kind") in ("crypto_up", "bist_day")]
    if existing:
        return []
    out = []
    now_tr = datetime.now(TR)
    close = _at(today, OPEN_UNTIL)
    if close - now_tr < timedelta(hours=1):   # geç açıldıysa (sunucu uyandı / elle): pencere en az ~2 saat
        close = (now_tr + timedelta(hours=2)).replace(minute=0, second=0, microsecond=0)
    for item in ("BTC", ALTS[today.toordinal() % len(ALTS)]):
        out.append({"kind": "crypto_up", "item": item,
                    "text": f"{item}, {close:%d.%m %H:%M} ile 24 saat sonrası arasında yükselecek mi?",
                    "open_until": _iso(close), "resolve_at": _iso(close + timedelta(days=1))})
    if today.weekday() < 5 and now_tr < _at(today, BIST_OPEN_UNTIL) - timedelta(minutes=10):
        out.append({"kind": "bist_day", "item": "BIST:XU100",
                    "text": f"BIST 100, {today:%d.%m} kapanışında bir önceki kapanışın üstünde mi olacak?",
                    "open_until": _iso(_at(today, BIST_OPEN_UNTIL)), "resolve_at": _iso(_at(today, BIST_RESOLVE))})
    rows = []
    for q in out:
        q.update({"created_at": _iso(_now()), "status": "open", "bot_prob": round(_bot_prob(q["item"]), 3)})
        row = store.insert("kahin_questions", q)
        rows.append(row)
        if row.get("id") is not None:
            store.insert("kahin_predictions", {"question_id": row["id"], "user_id": BOT_ID, "chat_id": 0,
                                               "prob": q["bot_prob"], "at": _iso(_now())}, upsert=True)
    return rows


def create_manual(text: str, deadline: datetime, created_by: int) -> dict:
    """Yönetici sorusu (ör. enflasyon). Tahminler deadline'da kapanır, sonucu yönetici girer."""
    return store.insert("kahin_questions", {"kind": "manual", "item": "", "text": text[:300],
                                            "open_until": _iso(deadline), "resolve_at": _iso(deadline),
                                            "status": "open", "created_at": _iso(_now()),
                                            "created_by": created_by})


def open_questions() -> list[dict]:
    qs = store.select("kahin_questions", {"status": "open"})
    now = _now()
    return sorted([q for q in qs if _parse(q["open_until"]) > now], key=lambda q: q["open_until"])


def get_question(qid: int) -> dict | None:
    rows = store.select("kahin_questions", {"id": qid})
    return rows[0] if rows else None


def predictions(qid: int) -> list[dict]:
    return store.select("kahin_predictions", {"question_id": qid})


def predict(qid: int, user_id: int, chat_id: int, prob: float) -> str | None:
    """Tahmin kaydeder (kapanana kadar değiştirilebilir). Hata varsa açıklama döner."""
    q = get_question(qid)
    if not q or q.get("status") != "open" or _parse(q["open_until"]) <= _now():
        return "Bu sorunun tahmin süresi doldu."
    store.insert("kahin_predictions", {"question_id": qid, "user_id": user_id, "chat_id": chat_id,
                                       "prob": prob, "at": _iso(_now())}, upsert=True)
    return None


def crowd(qid: int) -> tuple[float | None, int]:
    """Topluluk tahmini (bot hariç, ortalama) ve kişi sayısı."""
    ps = [float(p["prob"]) for p in predictions(qid) if int(p["user_id"]) != BOT_ID]
    return (sum(ps) / len(ps), len(ps)) if ps else (None, 0)


def question_text(q: dict) -> str:
    """Soru mesajı (HTML)."""
    import html
    L = [f"🔮 <b>KÂHİN — Soru #{q['id']}</b>", html.escape(q["text"], quote=False)]
    L.append(f"⏳ Tahminler {fmt_tr(_parse(q['open_until']))}'de kapanır"
             + (f" · sonuç {fmt_tr(_parse(q['resolve_at']))}" if q["kind"] != "manual" else ""))
    if q["kind"] == "crypto_up":
        try:
            import market
            p = market.current_price(q["item"])
            L.append(f"Şu an: ${p:,.2f}" if p >= 1 else f"Şu an: ${p:.6g}")
        except Exception:  # noqa: BLE001
            pass
    c, n = crowd(q["id"])
    extra = []
    if q.get("bot_prob") is not None:
        extra.append(f"{BOT_NAME}: %{float(q['bot_prob']) * 100:.0f}")
    extra.append(f"Topluluk: %{c * 100:.0f} ({n} kişi)" if n else "Topluluk: henüz tahmin yok")
    L.append(" · ".join(extra))
    L.append("<i>EVET olma olasılığı ne? (%50 = bilmiyorum, 0 puan)</i>")
    return "\n".join(L)


# ---------------- Kapanış ve sonuç ----------------
def _price_at(item: str, ts: datetime) -> float | None:
    """Kriptoda ts dakikasının açılış fiyatı (Binance/Bybit 1 dk mum)."""
    from data import get_klines_since
    df = get_klines_since(item + "USDT", "1m", int(ts.timestamp() * 1000), 2)
    if df.empty or df.index[0] > ts + timedelta(minutes=2):
        return None
    return float(df["open"].iloc[0])


def _bist_day(day) -> tuple[float, float] | None:
    """BIST 100'ün o günkü kapanışı ve önceki kapanış (yoksa None: tatil / veri gelmedi)."""
    from data import get_stock_klines
    df, _ = get_stock_klines("XU100.IS", "1d", "3mo")
    dates = [t.astimezone(TR).date() for t in df.index]
    if day not in dates:
        return None
    i = dates.index(day)
    return (float(df["close"].iloc[i - 1]), float(df["close"].iloc[i])) if i > 0 else None


def tick() -> list[tuple[int, str]]:
    """Her birkaç dakikada: süresi dolan tahmin pencerelerini kapat, zamanı gelenleri sonuçlandır.
    Döner: [(sohbet, mesaj)] — sonuç bildirimleri."""
    now, msgs = _now(), []
    for q in store.select("kahin_questions", {"status": "open"}):
        if _parse(q["open_until"]) > now:
            continue
        vals = {"status": "closed"}
        if q["kind"] == "crypto_up":
            try:
                p = _price_at(q["item"], _parse(q["open_until"]))
                if p is None:
                    continue
                vals["base_price"] = p
            except Exception as ex:  # noqa: BLE001
                log.warning("Kıyas fiyatı alınamadı (#%s): %s", q["id"], ex)
                continue
        store.update("kahin_questions", vals, {"id": q["id"]})
    for q in store.select("kahin_questions", {"status": "closed"}):
        if q["kind"] == "manual" or _parse(q["resolve_at"]) > now:
            continue
        try:
            outcome, final, base = None, None, q.get("base_price")
            if q["kind"] == "crypto_up":
                final = _price_at(q["item"], _parse(q["resolve_at"]))
                if final is not None and base is not None:
                    outcome = int(final > float(base))
            elif q["kind"] == "bist_day":
                r = _bist_day(_parse(q["resolve_at"]).astimezone(TR).date())
                if r:
                    base, final = r
                    outcome = int(final > base)
            if outcome is None:
                if now - _parse(q["resolve_at"]) > VOID_AFTER:
                    store.update("kahin_questions", {"status": "void"}, {"id": q["id"]})
                    msgs += result_messages(q, None)
                continue
            msgs += resolve(q, outcome, base, final)
        except Exception as ex:  # noqa: BLE001
            log.warning("Soru sonuçlandırılamadı (#%s): %s", q.get("id"), ex)
    return msgs


def resolve(q: dict, outcome: int, base=None, final=None) -> list[tuple[int, str]]:
    """Sonucu yazar, her tahmine puan verir, sohbet başına sonuç mesajlarını döndürür."""
    vals = {"status": "resolved", "outcome": outcome}
    if base is not None:
        vals["base_price"] = float(base)
    if final is not None:
        vals["final_price"] = float(final)
    store.update("kahin_questions", vals, {"id": q["id"]})
    for p in predictions(q["id"]):
        store.update("kahin_predictions", {"points": points(float(p["prob"]), outcome)},
                     {"question_id": q["id"], "user_id": p["user_id"]})
    q = {**q, **vals}
    return result_messages(q, outcome)


def resolve_manual(qid: int, answer: str) -> list[tuple[int, str]] | str:
    q = get_question(qid)
    if not q:
        return "Bu numarada soru yok."
    if q["status"] in ("resolved", "void"):
        return "Bu soru zaten sonuçlandı."
    if answer in ("iptal", "void"):
        store.update("kahin_questions", {"status": "void"}, {"id": qid})
        return result_messages(q, None)
    return resolve(q, 1 if answer in ("evet", "yes", "1") else 0)


def result_messages(q: dict, outcome: int | None) -> list[tuple[int, str]]:
    import html
    ps = predictions(q["id"])
    names = players()
    head = f"🔮 <b>KÂHİN — Sonuç #{q['id']}</b>\n{html.escape(q['text'], quote=False)}\n"
    if outcome is None:
        head += "⚪ Soru iptal edildi (sonuç verisi alınamadı / tatil) — puan yok."
    else:
        head += f"Sonuç: <b>{'✅ EVET' if outcome else '❌ HAYIR'}</b>"
        if q.get("base_price") is not None and q.get("final_price") is not None:
            b, f = float(q["base_price"]), float(q["final_price"])
            head += f" ({_label(q.get('item', ''))} {b:,.6g} → {f:,.6g}, {(f / b - 1) * 100:+.2f}%)"
    bot = next((p for p in ps if int(p["user_id"]) == BOT_ID), None)
    by_chat: dict[int, list] = {}
    for p in ps:
        if int(p["user_id"]) != BOT_ID and p.get("chat_id"):
            by_chat.setdefault(int(p["chat_id"]), []).append(p)
    c, n = crowd(q["id"])
    out = []
    for chat, lst in by_chat.items():
        L = [head]
        if outcome is not None:
            for p in sorted(lst, key=lambda x: -points(float(x["prob"]), outcome)):
                nm = html.escape((names.get(int(p["user_id"])) or {}).get("name", "?"))
                L.append(f"• {nm}: %{float(p['prob']) * 100:.0f} → <b>{points(float(p['prob']), outcome):+.0f}</b> puan")
            if bot:
                L.append(f"• {BOT_NAME}: %{float(bot['prob']) * 100:.0f} → {points(float(bot['prob']), outcome):+.0f}")
            if n:
                L.append(f"Topluluk ortalaması %{c * 100:.0f} ({n} kişi)")
        L.append("Sıralama: /kahin tablo · karnen: /kahin karne")
        out.append((chat, "\n".join(L)))
    return out


# ---------------- Sıralama ve karne ----------------
def _scored(since: datetime | None = None) -> list[dict]:
    qs = {int(q["id"]): q for q in store.select("kahin_questions", {"status": "resolved"})}
    out = []
    for p in store.select("kahin_predictions"):
        q = qs.get(int(p["question_id"]))
        if not q or p.get("points") is None:
            continue
        if since and _parse(q["resolve_at"]) < since:
            continue
        out.append({**p, "outcome": int(q["outcome"])})
    return out


def leaderboard_text(days: int | None = 7) -> str:
    import html
    since = _now() - timedelta(days=days) if days else None
    rows = _scored(since)
    names = players()
    agg: dict[int, list] = {}
    for r in rows:
        agg.setdefault(int(r["user_id"]), []).append(float(r["points"]))
    title = f"son {days} gün" if days else "tüm zamanlar"
    if not agg:
        return f"🏆 <b>KÂHİN sıralaması — {title}</b>\nHenüz sonuçlanmış tahmin yok. Sorular: /kahin"
    L = [f"🏆 <b>KÂHİN sıralaması — {title}</b>", "<i>toplam puan · tahmin sayısı · tahmin başı ortalama</i>"]
    people = sorted(((u, v) for u, v in agg.items() if u != BOT_ID), key=lambda x: -sum(x[1]))
    medals = ["🥇", "🥈", "🥉"]
    for i, (u, v) in enumerate(people[:15]):
        nm = html.escape((names.get(u) or {}).get("name", "?"))
        L.append(f"{medals[i] if i < 3 else f'{i + 1}.'} {nm}: <b>{sum(v):+.0f}</b> · {len(v)} · {sum(v) / len(v):+.1f}")
    if BOT_ID in agg:
        v = agg[BOT_ID]
        beaten = sum(1 for _, pv in people if len(pv) >= MIN_RANKED and sum(pv) / len(pv) > sum(v) / len(v))
        L.append(f"\n{BOT_NAME}: {sum(v):+.0f} · {len(v)} · {sum(v) / len(v):+.1f} — botu geçen: {beaten} kişi "
                 f"(en az {MIN_RANKED} tahmin, ortalamaya göre)")
    L.append("\n<i>Puan: %50 = 0 (yazı-tura). Emin olup bilmek çok kazandırır, emin olup yanılmak daha çok "
             "kaybettirir — en iyisi gerçekten inandığın olasılığı vermek.</i>")
    return "\n".join(L)


def scorecard_text(user_id: int) -> str:
    import html
    rows = [r for r in _scored() if int(r["user_id"]) == user_id]
    me = players().get(user_id) or {}
    L = [f"📒 <b>KÂHİN karnen — {html.escape(me.get('name', '?'))}</b>"]
    if not rows:
        return L[0] + "\nHenüz sonuçlanmış tahminin yok. Sorular: /kahin"
    pts = [float(r["points"]) for r in rows]
    brier = sum((float(r["prob"]) - r["outcome"]) ** 2 for r in rows) / len(rows)
    L.append(f"{len(rows)} tahmin · toplam <b>{sum(pts):+.0f}</b> puan · tahmin başı {sum(pts) / len(pts):+.1f}")
    L.append(f"Brier skoru {brier:.3f} (yazı-tura 0.250; düşük = iyi)")
    bot = {int(r["question_id"]): float(r["points"]) for r in _scored() if int(r["user_id"]) == BOT_ID}
    common = [r for r in rows if int(r["question_id"]) in bot]
    if common:
        win = sum(1 for r in common if float(r["points"]) > bot[int(r["question_id"])])
        L.append(f"Botla aynı sorularda: botu geçtiğin soru {win}/{len(common)}")
    L.append("\n<b>Kalibrasyon</b> (dediğin olasılık → gerçekte EVET çıkma oranı)")
    for pr in PROBS:
        g = [r for r in rows if round(float(r["prob"]) * 100) == pr]
        if g:
            L.append(f"• %{pr} dediğinde: {len(g)} soruda %{100 * sum(r['outcome'] for r in g) / len(g):.0f} EVET")
    L.append("<i>İyi kâhin: %70 dediklerinin ~%70'i gerçekleşir.</i>")
    return "\n".join(L)


HELP = ("🔮 <b>KÂHİN — tahmin ligi</b>\n"
        "Her gün 09:30'da sonucu gerçeğin belirlediği sorular açılır (kripto 24 saat, BIST 100 gün sonu). "
        "Butonlarla EVET olasılığını ver; sonuç otomatik ölçülür.\n\n"
        "<b>Puan</b> = 100 × (0.25 − (tahmin − sonuç)²) / 0.25 → %50 = 0, %90 ve doğru = +96, "
        "%90 ve yanlış = −224. Kazanmanın yolu gerçekten inandığın olasılığı vermek.\n"
        f"{BOT_NAME} da oynuyor — onu yenebilir misin?\n\n"
        "/kahin — açık sorular · /kahin tablo — haftalık sıralama · /kahin tablo tum\n"
        "/kahin karne — puanın ve kalibrasyonun · /kahin ad Takma Ad — görünen adın\n"
        "/kahin bildirim kapat|ac — günlük soruları alma/al\n\n"
        "<i>Oyundur: gerçek para yok, yatırım tavsiyesi değildir.</i>")
