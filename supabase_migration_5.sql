-- 5. güncelleme: Kâhin (tahmin ligi) tabloları.
-- Supabase > SQL Editor'e yapıştırıp "Run" deyin (bir kez; tekrar çalıştırmak zararsızdır).

create table if not exists kahin_players (
  user_id    bigint primary key,              -- Telegram kullanıcı no (0 = 🤖 Analiz Botu)
  name       text   not null,                 -- görünen ad (/kahin ad ile değişir)
  chat_id    bigint,                          -- son tahmin yaptığı sohbet (günlük sorular buraya gelir)
  notify     boolean not null default true,   -- günlük soruları al
  joined_at  timestamptz not null default now()
);

create table if not exists kahin_questions (
  id           bigserial primary key,
  created_at   timestamptz not null default now(),
  kind         text not null,                  -- crypto_up | bist_day | manual
  item         text,                           -- 'BTC', 'BIST:XU100' (manual: boş)
  text         text not null,
  open_until   timestamptz not null,           -- tahminler bu anda kapanır (kriptoda kıyas fiyatı da bu an)
  resolve_at   timestamptz not null,           -- sonucun ölçüleceği an (manual: yönetici girer)
  status       text not null default 'open',   -- open | closed | resolved | void
  base_price   numeric,
  final_price  numeric,
  outcome      smallint,                       -- 1 = EVET, 0 = HAYIR
  bot_prob     numeric,                        -- analiz botunun tahmini
  created_by   bigint
);
create index if not exists kahin_questions_status_idx on kahin_questions (status);

create table if not exists kahin_predictions (
  question_id  bigint not null,
  user_id      bigint not null,
  chat_id      bigint,                         -- tahminin yapıldığı sohbet (sonuç buraya gönderilir)
  prob         numeric not null,               -- EVET olasılığı (0.1 … 0.9)
  at           timestamptz not null default now(),
  points       numeric,                        -- sonuçlanınca: 100 × (0.25 − (prob − sonuç)²) / 0.25
  primary key (question_id, user_id)
);

alter table kahin_players     enable row level security;
alter table kahin_questions   enable row level security;
alter table kahin_predictions enable row level security;
