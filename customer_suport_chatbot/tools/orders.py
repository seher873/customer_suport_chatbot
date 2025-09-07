# tools/orders.py
from agents import function_tool

async def order_error(order_id: str):
    return f"Sorry, order {order_id} not found!"

@function_tool(is_enabled=lambda query: "order" in query.lower(), error_function=order_error)
async def get_order_status(order_id: str):
    print("Order tool fired")
    try:
        # Simulate order lookup
        orders = {"123": "Shipped", "124": "Processing",  "125":"Delivered"}
        return orders[order_id]
    except KeyError:
        return await order_error(order_id)
