
-- I päring: Kanali efektiivsuse, klientide arvu, käive, AOV ja müük per klient
-- Tuvastada iga turunduskanali unikaalsed kliendid, tehingud, kogukäive, keskmine tellimuse väärtus (AOV) ja müük kliendi kohta

select
  source,
  count(*) as arv
from web_logs
group by source
order by source desc;


with puhastatud_web_logs as(
-- O.samm: Kirjapiltide ühtlustamine ja puhtad kanalite nimed
  select
    customer_id,
    log_id,
    case
      when lower(trim(source)) in (
        'google', 'google_ads'
      ) then 'google_ads'
      when lower(trim(source)) in(
        'google organic', 'google_organic'
      ) then 'google_organic'
      when lower(trim(source)) in(
        'fb', 'facebook'
      ) then 'facebook'
      when lower(trim(source)) in(
        'facebook ads', 'facebook_ads', 'fb_ads'
      ) then 'facebook_ads'
      when lower(trim(source)) in(
        'ig', 'instagram'
      ) then 'instagram'
      when lower(trim(source)) in(
        'instagram_ads', 'ig_ads'
      ) then 'instagram_ads'
      when lower(trim(source)) = 'email_campaign' then 'email'
      else lower(trim(source))
    end as turunduskanal
  from web_logs
  where customer_id is not null
  and source is not null
),
kliendi_esimene_kanal as(
-- 1.samm: Esimene puutepunkt (First Touch Attribution) 
  select
    customer_id,
    turunduskanal,
    row_number() over(
      partition by customer_id
      order by log_id asc
    ) as rn
  from puhastatud_web_logs
),
esmane_kanal as(
  select
    customer_id,
    turunduskanal
  from kliendi_esimene_kanal
  where rn = 1
),
puhastatud_kliendid as(
-- 2. samm customers tabeli kaasamine deduplitseeritult (vältimaks käibe kordumist)  
  select
    distinct customer_id
  from customers
  where customer_id is not null
),
kliendi_myygid as(
-- 3. samm: Myykide summeerimine kliendiregistri (customers) pohiselt  
  select
    s.customer_id,
    sum(s.total_price) as kliendi_kaive,
    count(s.sale_id) as kliendi_tehingud
  from sales s
  left join puhastatud_kliendid c
    on s.customer_id = c.customer_id
  group by s.customer_id
)
-- 4. samm: Lõppgruppeerimine turunduskanali kaupa
select
  coalesce(
    k.turunduskanal, 'Otsemüük/ Ilma veebilogita'
  ) as turunduskanal,
  count(distinct m.customer_id) as unikaalseid_kliente,
  sum(m.kliendi_tehingud) as tehinguid_kokku,
  sum(m.kliendi_kaive) as kanali_kaive,
  round(
    sum(m.kliendi_kaive) / nullif(sum(m.kliendi_tehingud), 0), 2
  ) as keskmine_tellimus_aov,
  round(
    sum(m.kliendi_kaive) / nullif(count(distinct m.customer_id), 0), 2
  ) as myyk_per_klient,
  sum(sum(m.kliendi_kaive)) over() as US_kogukaive
from kliendi_myygid m
left join esmane_kanal k
  on m.customer_id = k.customer_id
group by coalesce(
  k.turunduskanal,
  'Otsemüük/ Ilma veebilogita'
)
order by kanali_kaive desc;


--2.päring (Advanced): CTE + Kanali kaibe osakaal % kogu ettevotte kaibest
-- (Kaasab sales, customers, web_logs; aknafunktsioon sum() over())

with puhastatud_web_logs as(
-- O.samm: Kirjapiltide ühtlustamine ja puhtad kanalite nimed
  select
    customer_id,
    log_id,
    case
      when lower(trim(source)) in (
        'google', 'google_ads'
      ) then 'google_ads'
      when lower(trim(source)) in(
        'google organic', 'google_organic'
      ) then 'google_organic'
      when lower(trim(source)) in(
        'fb', 'facebook'
      ) then 'facebook'
      when lower(trim(source)) in(
        'facebook ads', 'facebook_ads', 'fb_ads'
      ) then 'facebook_ads'
      when lower(trim(source)) in(
        'ig', 'instagram'
      ) then 'instagram'
      when lower(trim(source)) in(
        'instagram_ads', 'ig_ads'
      ) then 'instagram_ads'
      when lower(trim(source)) = 'email_campaign' then 'email'
      else lower(trim(source))
    end as turunduskanal
  from web_logs
  where customer_id is not null
  and source is not null
),
kliendi_esimene_kanal as(
  select
    customer_id,
    turunduskanal,
    row_number() over(
      partition by customer_id
      order by log_id asc
    ) as rn
  from puhastatud_web_logs
),
esmane_kanal as(
  select
    customer_id,
    turunduskanal
  from kliendi_esimene_kanal
  where rn = 1
),
puhastatud_kliendid as(
  select
    distinct customer_id
  from customers
  where customer_id is not null
),
kanali_kogukaive as(
  select
    coalesce(
      k.turunduskanal,
      'Otsemyyk/ Ilma veebilogita'
    ) as turunduskanal,
    count(distinct s.customer_id) as unikaalseid_kliente,
    sum(s.total_price) as kanali_kaive
  from sales s
  left join puhastatud_kliendid c
    on s.customer_id = c.customer_id
  left join esmane_kanal k
    on s.customer_id = k.customer_id
  group by coalesce(
    k.turunduskanal,
    'Otsemyyk/ Ilma veebilogita'
  )
)
select
  turunduskanal,
  unikaalseid_kliente,
  kanali_kaive,
  sum(kanali_kaive) over() as ettevotte_kogukaive,
  round(100 * kanali_kaive / sum(kanali_kaive) over(), 0) as osakaal_kogukaibest_pct
from kanali_kogukaive
order by kanali_kaive desc;


-- PÄRING 3 (Advanced): Kampaaniate kuised trendid ja kuust-kuusse kasv (MoM%)
-- (Kasutab YYYY-MM formaati ja LAG() aknafunktsiooni; kaasab sales, customers, web_logs)

with puhastatud_web_logs as(
-- O.samm: Kirjapiltide ühtlustamine ja puhtad kanalite nimed
  select
    customer_id,
    log_id,
    case
      when lower(trim(source)) in (
        'google', 'google_ads'
      ) then 'google_ads'
      when lower(trim(source)) in(
        'google organic', 'google_organic'
      ) then 'google_organic'
      when lower(trim(source)) in(
        'fb', 'facebook'
      ) then 'facebook'
      when lower(trim(source)) in(
        'facebook ads', 'facebook_ads', 'fb_ads'
      ) then 'facebook_ads'
      when lower(trim(source)) in(
        'ig', 'instagram'
      ) then 'instagram'
      when lower(trim(source)) in(
        'instagram_ads', 'ig_ads'
      ) then 'instagram_ads'
      when lower(trim(source)) = 'email_campaign' then 'email'
      else lower(trim(source))
    end as turunduskanal
  from web_logs
  where customer_id is not null
  and source is not null
),
kliendi_esimene_kanal as(
  select
    customer_id,
    turunduskanal,
    row_number() over(
      partition by customer_id
      order by log_id asc
    ) as rn
  from puhastatud_web_logs
),
esmane_kanal as(
  select
    customer_id,
    turunduskanal
  from kliendi_esimene_kanal
  where rn = 1
),
puhastatud_kliendid as(
  select
    distinct customer_id
  from customers
  where customer_id is not null
),
kuine_kaive as(
  select
    coalesce(
      k.turunduskanal,
      'Otsemyyk/ Ilma veebilogita'
    ) as turunduskanal,
    to_char(s.sale_date, 'YYYY-MM') as kuu,
    sum(s.total_price) as kogukaive,
    count(s.sale_id) as tellimusi_kuus
  from sales s
  left join puhastatud_kliendid c
    on s.customer_id = c.customer_id
  left join esmane_kanal k
    on s.customer_id = k.customer_id
  group by 
    coalesce(
      k.turunduskanal,
      'Otsemyyk/ Ilma veebilogita'
    ),
    to_char(s.sale_date, 'YYYY-MM')
)
select
  turunduskanal,
  kuu,
  kogukaive,
  tellimusi_kuus,
-- Leiab eelmise kuu kaibe
  lag(kogukaive) over(
    partition by turunduskanal
    order by kuu asc
  ) as eelmise_kuu_kaive,
-- Kuust-kuusse kasv protsentides (MoM %)
  round(
    100 * (kogukaive - lag(kogukaive) over(
      partition by turunduskanal
      order by kuu asc
    )
  ) / nullif (lag(kogukaive) over(
    partition by turunduskanal
    order by kuu asc
    ),
    0),
    0
  ) as kasvu_pct_mom
from kuine_kaive
order by turunduskanal, kuu desc;

