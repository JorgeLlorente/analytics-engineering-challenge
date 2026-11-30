CREATE TABLE [dbo].[fact_orders] (
    [order_id]           VARCHAR (50)    NULL,
    [customer_id]        VARCHAR (50)    NULL,
    [date_date]          DATE            NULL,
    [net_sales]          DECIMAL (18, 2) NULL,
    [qty_product]        INT             NULL,
    [order_segmentation] VARCHAR (9)     NULL
);


GO