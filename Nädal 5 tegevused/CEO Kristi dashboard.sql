-- 1. Küsimus: Kas me kasvame või sureme. (Käibe igakuine trend)

select
  date_trunc('month', sale_date) as kuu,
  count(sale_id) as tehinguid_kokku,
  sum(total_price) as kogukaive,
  round(
    avg(total_price),
    2
  ) as keskmine_tellimus_aov
from sales
group by date_trunc('month', sale_date)
order by kuu asc;

-- 2. Kysimus
-- A: Mis tooted myyvad? (Top10 toodet kaibe jargi)
create or replace view v_ceo_tooted_top10 as
select
  p.product_name,
  sum(s.quantity) as myydud_kogus,
  sum(s.total_price) as toote_kaive
from sales s
left join products p
  on s.product_id = p.product_id
group by
  p.product_name,
  p.category
order by toote_kaive desc
limit 10;

-- B: Tootekategooriate kaibejagunevus ja osakaal(%)
create or replace view v_ceo_kaibe_jagunemine as
select
  p.category as kategooria,
  count(s.sale_id) as tehinguid_kokku,
  sum(s.total_price) as kategooria_kaive,
  round(
    100 * sum(s.total_price) / sum(sum(s.total_price)) over(), 1
  ) as osakaal_pct
from sales s
left join products p
  on s.product_id = p.product_id
group by p.category
order by kategooria_kaive desc;

-- 3. Kysimus: Kust tulevad meie kliendid? (Esindused vs veebipood)
create or replace view v_ceo_kliendi_paritolud as
select
  coalesce(
    s.store_location, 'Online / Veebipood'
  ) as myygikeskus,
  count(distinct s.customer_id) as unikaalseid_kliente,
  count(s.sale_id) as tehingute_arv,
  sum(s.total_price) as uksuse_kaive,
  round(
    avg(s.total_price),
    2
  ) as keskmine_tellimus_aov
from sales s
group by coalesce(s.store_location, 'Online / Veebipood')
order by uksuse_kaive desc;


-- 4. Kysimus: Kas turundus tootab? (Turunduskanalite ROI & Myyk kliendi kohta)
create or replace view v_ceo_turunduskanaliteROI as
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
kliendi_myygid as(
  select
    customer_id,
    sum(total_price) as kliendi_kaive,
    count(sale_id) as kliendi_tehingud
  from sales
  group by customer_id
)
select
  coalesce(k.turunduskanal, 'Otsemyyk / Ilma veebilogita') as turunduskanal,
  count(distinct m.customer_id) as unikaalseid_kliente,
  sum(m.kliendi_tehingud) as tehinguid_kokku,
  sum(m.kliendi_kaive) as kanali_kaive,
  round(
    sum(m.kliendi_kaive) / nullif(count(distinct m.customer_id), 0)
  ) as myyk_per_klient
from kliendi_myygid m
left join esmane_kanal k
  on m.customer_id = k.customer_id
group by coalesce(k.turunduskanal, 'Otsemyyk / Ilma veebilogita')
order by kanali_kaive desc;

--5.paring: Kokkuvotlikud KPId

create or replace view v_kristi_kpi as
select
  sum(total_price) as kogukaive,
  count(distinct customer_id) as unikaalseid_kliente,
  count(sale_id) as tehinguid_kokku,
  round(
    sum(total_price) / count(sale_id),
    0 
  ) as keskmine_tellimus_aov,
  round(
    sum(
      case when store_location is null or lower(store_location) like 'online' then total_price else 0 end
    ) / sum(total_price) * 100,
    1
  ) as epoe_osakaal_pct
from sales;

select
  channel,
  count(*)
from sales
group by channel;
