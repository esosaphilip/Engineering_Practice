from config import validate_open_hours
import logging
from models import Order

logger = logging.getLogger(__name__)

logging.basicConfig(level=logging.WARNING)



def validate_order(quantity, price):
    if quantity <= 0:
        raise ValueError("please add Quantity.")
    if price < 0:
        raise ValueError("please enter the correct price.")



def make_order(item, quantity, price) -> float:
    validate_open_hours()
    validate_order(quantity, price)
    order = Order(item, quantity, price)

    stru = {
        "item": item,
        "quantity":quantity,
        "price": price
    }
    
    total_amount = order.totals(quantity, price)

    return total_amount



def make_batch_order(orders: list[dict]) -> dict:
    total = 0.0
    processed_count = 0
    failed_orders = []

    for order in orders:
        try:
            # 1. call make_order and KEEP what it returns
            single_order = make_order(order["item"],order["quantity"],order["price"])
            # 2. add that to total, and add 1 to processed_count
            total += single_order
            processed_count += 1  
        except ValueError as error:
            # 3. log the warning
            logger.warning(f"message: {error}")
            # 4. add {"item": ..., "error": ...} to failed_orders
            failed_orders.append({"item": order["item"], "error": str(error)})

    return {
        "total": total,
        "processed_count":processed_count,
        "failed_orders": failed_orders,
        "failed_count":len(failed_orders)

        # 5. the four values: total, processed count, failed orders, failed count
    }
