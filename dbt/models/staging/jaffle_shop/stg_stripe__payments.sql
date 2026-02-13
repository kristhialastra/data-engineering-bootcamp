select
    "ID" as payment_id,
    "ORDERID" as order_id,
    "PAYMENTMETHOD" as payment_method,
    "STATUS" as status,
    "AMOUNT" as amount,
    "CREATED" as created_at

from {{ ref('jaffle_shop_payments') }}