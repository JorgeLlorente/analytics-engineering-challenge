create view [dbo].[int_orders_qty] as 

select
    order_id,
    sum(qty) as qty_product
from [DWH].[dbo].[stg_sales]
group by order_id;

GO