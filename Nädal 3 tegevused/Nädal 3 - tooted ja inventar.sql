select *
from inventory;

select 
  count(*)
from sales_test;

select *  
from products;

select
  count(*)
  from products;

-- Müümata toodete ja inventuuri analüüs
-- Milliseid tooteid pole kunagi müüdud?
-- Milliseid tooteid müüakse kõige rohkem?
-- Inventuuri soovitused Annale ja Toomasele!

-- Panen kokku s+p ja p+i tabelid vastavalt vajadusele.
select
  p.product_id,
  i.inventory_id,
  p.product_name,
  p.category,
  p.subcategory,
  p.cost_price,
  p.retail_price,
  p.created_at,
  i.last_updated
from products p
left join inventory i
  on p.product_id = i.inventory_id;

select
  s.product_id,
  p.product_name,
  p.category,
  p.subcategory,
  p.cost_price,
  p.retail_price,
  s.unit_price,
  p.created_at
from sales_test s
left join products p
  on s.product_id = p.product_id;
--

--  Milliseid tooteid pole kunagi müüdud?

select
 p.product_id,
 p.product_name,
 p.category,
 p.subcategory,
 p.retail_price,
 s.sale_id
from products p
left join sales s
  on p.product_id = s.product_id
where s.sale_id is null;

select
  count(*) as müümata_tooted
from products p
left join sales s
  on p.product_id = s.product_id
where sale_id is null;

-- Tulemus - 12 unikaalse product_id-ga toodet, mida ei esine müügitabelis ehk pole kunagi müüdud.
-- Loen müümata kaubad kokku

-- Uurn välja, mis on top10 kõige enim müüdud kaubad. 

select
  p.product_id,
  p.product_name,
  p.category,
  p.subcategory,
  count(s.sale_id) as müükide_arv,
  sum(s.total_price) as kogumüük
from products p
inner join sales s
  on p.product_id = s.product_id
group by 
  p.product_id,
  p.product_name,
  p.category,
  p.category,
  p.subcategory
order by kogumüük desc
limit 10;

-- Tuvastatud top10 enim müüdud toodet.

-- Teostan analüüsi kategooriate kaupa.

select
  p.category,
  count(distinct p.product_id) as tooteid,
  count(s.sale_id) as müüke,
  sum(s.total_price) as kogumüüke
from products p
left join sales s
  on p.product_id = s.product_id
group by category
order by kogumüüke asc;

-- ühendada inventuuriga - millised tooted on laos

select
  p.product_name,
  p.category,
  i.location,
  i.quantity_available,
  i.reorder_point,
  case
    when i.quantity_available <= i.reorder_point then 'TELLI JUURDE'
    else 'OK'
  end as staatus,
  case
    when i.quantity_available < 0 then 'PROBLEEM'
    else 'OK'
  end as staatuse_kontroll
from products p
left join inventory i
  on p.product_id = i.product_id
order by i.quantity_available asc;

-- TUVASTATUD 10 probleemse (vähem kui 0 toodet laos) quantity_available staatusega toodet!!!!

-- Kolme tabeli ühendamisel tuvastada tooted, mida pole kunagi müüdud.

select
  p.product_name,
  p.category,
  p.retail_price,
  i.quantity_available,
  (p.retail_price * i.quantity_available) as kinni_olev_raha
from products p
left join inventory i
  on p.product_id = i.product_id
left join sales s
   on i.product_id = s.product_id
where sale_id is null
and
  i.quantity_available > 0
order by kinni_olev_raha desc;

-- Tooted, mida ei ole kunagi müüdud puuduvad!! -- Äriline risk seoses kapitaliga, mis on kinni kaubas, mis ei liigu antud hetkel puudub!
