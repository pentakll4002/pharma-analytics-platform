{% snapshot snap_products %}

{{
    config(
        target_schema='SNAPSHOTS',
        unique_key='product_id',
        strategy='check',
        check_cols='all',
        invalidate_hard_deletes=True
    )
}}

SELECT
    product_key,
    product_id,
    product_name
FROM {{ ref('dim_products') }}

{% endsnapshot %}
