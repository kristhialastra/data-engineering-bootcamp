{% macro clean_stale_models(database=target.database, schema=target.schema, days=7, dry_run=True) %}

    {% set get_drop_commands_query %}
        select
            case
                when t.table_type = 'VIEW'
                    then 'VIEW'
                else
                    'TABLE'
            end as drop_type,
            'DROP ' || case when t.table_type = 'VIEW' then 'VIEW' else 'TABLE' end
                || ' ' || t.table_schema || '.' || t.table_name || ';' as drop_command
        from information_schema.tables t
        left join pg_stat_user_tables s
            on s.relname = t.table_name
            and s.schemaname = t.table_schema
        where t.table_schema = '{{ schema }}'
        and t.table_catalog = '{{ database }}'
        and coalesce(s.last_analyze, s.last_autoanalyze) <= current_date - interval '{{ days }} days'
    {% endset %}

    {{ log('\nGenerating cleanup queries...\n', info=True) }}
    {% set drop_queries = run_query(get_drop_commands_query).columns[1].values() %}

    {% for query in drop_queries %}
        {% if dry_run %}
            {{ log(query, info=True) }}
        {% else %}
            {{ log('Dropping object with command: ' ~ query, info=True) }}
            {% do run_query(query) %}
        {% endif %}
    {% endfor %}

{% endmacro %}
