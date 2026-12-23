DATABASE_SCHEMA = {
    "revenue": {
        "table": "Payments",
        "columns": [
            "payment_id",
            "amount",
            "payment_date",
            "customer_id"
        ]
    },

    "sales": {
        "table": "Orders",
        "columns": [
            "order_id",
            "customer_id",
            "order_date",
            "total_amount"
        ]
    },

    "customers": {
        "table": "Customers",
        "columns": [
            "customer_id",
            "name",
            "email",
            "created_at"
        ]
    },

    "products": {
        "table": "Products",
        "columns": [
            "product_id",
            "product_name",
            "price"
        ]
    }
}



def get_revelant(category:str):
    schema=DATABASE_SCHEMA.get(category)
    if schema is not None:
        return "No relevant database schema found."
    return schema

