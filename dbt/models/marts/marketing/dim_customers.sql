{{ config(
    materialized = 'view'
) }}

with customers as (
    select * from {{ ref('stg_jaffle_shop__customers') }}
),

orders as (
    select * from {{ ref('stg_jaffle_shop__orders') }}
                  --- To let dbt know that those two stg models exist and I want to reuse that logic in these CTEs.
                  --- The argument inside is the name of the SQL file that we have in the stgs, which is also the name of the data object in our data platform
                  --- Need to build the 2 staging models first BEFORE it executed customers.sql because it was DEPENDENT on those 2 models being built.
                  --- When dbt compiles the model in runtime, it's gonna render any Jinja that it has in the file into pure SQL. So when it sees {{ ref('stg_jaffle_shop__customers') }} it's gonna replace that with the actual name of the table that was created from stg_jaffle_shop__customers.sql, which is something like "dbt_course_jaffle.stg_jaffle_shop__customers" or "internship.stg_jaffle_shop__customers" depending on the schema name that we have in our profile.
),



customer_orders as (
    select
        customer_id,
        min(order_date) as first_order_date,
        max(order_date) as most_recent_order_date,
        count(order_id) as number_of_orders
    from orders
    group by 1
),

customer_payments as (
    select
        customer_id,
        sum(amount) as lifetime_value
    from {{ ref('fct_orders') }}
    group by 1
),


final as (
    select
        customers.customer_id,
        customers.first_name,
        customers.last_name,
        customer_orders.first_order_date,
        customer_orders.most_recent_order_date,
        coalesce(customer_orders.number_of_orders, 0) as number_of_orders,
        coalesce(customer_payments.lifetime_value, 0) as lifetime_value

    from customers
    left join customer_orders using (customer_id)
    left join customer_payments using (customer_id)
)

select * from final