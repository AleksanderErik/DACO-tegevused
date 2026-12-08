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
