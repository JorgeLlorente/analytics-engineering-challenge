CREATE TABLE [dbo].[fact_sales] (
    [date_date]   DATE            NULL,
    [customer_id] VARCHAR (50)    NULL,
    [order_id]    VARCHAR (50)    NULL,
    [products_id] VARCHAR (50)    NULL,
    [net_sales]   DECIMAL (18, 2) NULL,
    [qty]         INT             NULL
);


GO