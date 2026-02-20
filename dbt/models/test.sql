-- test.sql
-- Purpose: Validates that the 'status' column in stg_jaffle_shop__orders
--          only contains accepted values. Any rows returned by this query
--          indicate a test failure — statuses found that are not in the
--          allowed list below.
--
-- Allowed statuses: 'placed', 'shipped', 'completed', 'returned', 'return_pending'
-- Source model: stg_jaffle_shop__orders

with all_values as (

    select
        status as value_field,
        count(*) as n_records

    from {{ ref('stg_jaffle_shop__orders') }}
    group by status
    )

select *
from all_values
where value_field not in (
    'placed','shipped','completed','returned','return_pending'
)
