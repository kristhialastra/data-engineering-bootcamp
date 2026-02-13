select
    "ID" as order_id,
    "USER_ID" as customer_id,
    "ORDER_DATE" as order_date,
    "STATUS" as status

--- previously'jaffle_shop_orders' to "grab the table that was created from my seed named jaffle_shop_orders." No need to hardcode any schema name, dbt figures it out automatically.

--- refactored version
from {{ source('jaffle_shop', 'jaffle_shop_orders') }}