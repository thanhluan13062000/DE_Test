from src.utils.helpers import call_api
from dotenv import load_dotenv
import os
from src.utils.logger import logger

load_dotenv()

def extract() -> dict:
    logger.info("Bắt đầu extract...")
    products = call_api(os.getenv("PRODUCTS_URL"))
    logger.info(f"Lấy được {products['total']} products")

    carts    = call_api(os.getenv("CARTS_URL"))
    logger.info(f"Lấy được {carts['total']} carts")

    users    = call_api(os.getenv("USERS_URL"))
    logger.info(f"Lấy được {users['total']} users")
    
    logger.info("Extract hoàn thành!")

    return {
        "products": products,
        "carts"   : carts,
        "users"   : users,
    }