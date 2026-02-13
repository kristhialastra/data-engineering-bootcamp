select 
        "ID" as customer_id,
        "FIRST_NAME",
        "LAST_NAME"

    from {{ ref('jaffle_shop_customers') }} --- It means "grab the table that was created from my seed named jaffle_shop_customers." No need to hardcode any schema name, dbt figures it out automatically.