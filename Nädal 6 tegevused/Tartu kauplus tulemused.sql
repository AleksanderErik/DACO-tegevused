-- 1. paring - Tartu igakuine müügitrend
create or replace view v_6Week_salestrend as
select
  to_char(sale_date, 'YYYY-MM') as kuu,
  sum(total_price) as kuine_kaive,
  count(sale_id) as kuine_tehingute_arv
from sales
where store_location = 'Tartu'
group by 1
order by 1;
  
-- 2.paring - Tartu top5 tooted
create or replace view v_6week_top5 as
select
  p.product_name,
  sum(s.total_price) as kaive,
  sum(s.quantity) as myydud_kogus,
  coalesce(i.quantity_available, 0) as tooteid_laos
from sales s
join products p
  on s.product_id = p.product_id
left join inventory i
  on p.product_id = i.product_id
  and lower(i.location) = lower(s.store_location)
where lower(s.store_location) = 'tartu' 
group by
  p.product_name,
  i.quantity_available
order by kaive desc
limit 5;

-- 3. paring - Benchmark Tallinna keskmine kuukaive
create or replace view v_6week_Talbench as
with tallinna_kuukaibed as(
  select
    to_char(sale_date, 'YYYY-MM') as kuu,
    sum(total_price) as kuine_kaive
  from sales
  where store_location = 'Tallinn'
  group by 1
)
select
  round(avg(kuine_kaive), 0) as tallinna_keskmine_kuukaive
from tallinna_kuukaibed;

-- 4.paring - Tartu KPId (kogukaive, tehingute arv, AOV, kliendid)
create or replace view v_6week_KPIs as
select
  round(sum(total_price), 0) as kogukaive,
  count(sale_id) as tehingute_arv,
  round(avg(total_price), 0) as keskmine_ostukorv_aov,
  count(distinct customer_id) as unikaalseid_kliente
from sales
where store_location = 'Tartu';

-- NB!! Siin tuleks tekitada ka YoY muutus

-- 5. paring - Kliendisegmentide jaotus Tartus
create or replace view v_6week_clientseg as
select
  coalesce(c.loyalty_tier, 'Maaramata / Tavaklient') as segment,
  count(distinct s.customer_id) as klientide_arv,
  count(distinct s.sale_id) as tehingute_arv,
  round(sum(s.total_price), 0) as kaive
from sales s
left join customers c
  on s.customer_id = c.customer_id
where store_location = 'Tartu'
group by 1
order by kaive desc;

