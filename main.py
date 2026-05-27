import json
from src.etl.extract import extract
from src.etl.transform import transform_product,transform_cart,transform_users
from src.etl.load import load_csv,load_raw
from src.utils.logger import logger

def run_extract() -> bool:
    try:
        logger.info("=== BẮT ĐẦU EXTRACT ===")
        data = extract()
        load_raw(data["products"], "products.json")
        load_raw(data["carts"],    "carts.json")
        load_raw(data["users"],    "users.json")
        logger.info("=== EXTRACT THÀNH CÔNG ===")
        return True
    except Exception as e:
        logger.error(f"Extract thất bại: {e}")
        return False      
    
def run_transform() -> bool:
    try:
        logger.info("=== BẮT ĐẦU TRANSFORM ===")
        # đọc từ raw
        with open("data/raw/products.json", "r", encoding="utf-8") as f:
            raw_products = json.load(f)
        with open("data/raw/carts.json", "r", encoding="utf-8") as f:
            raw_carts = json.load(f)
        with open("data/raw/users.json", "r", encoding="utf-8") as f:
            raw_users = json.load(f)

        # transform + lưu processed
        load_csv(transform_product(raw_products), "products.csv")
        load_csv(transform_cart(raw_carts),       "carts.csv")
        load_csv(transform_users(raw_users),      "users.csv")
        logger.info("=== TRANSFORM THÀNH CÔNG ===")
        return True
    except Exception as e:
        logger.error(f"Transform thất bại: {e}")
        return False

if __name__ == "__main__":
    if run_extract():
        run_transform()


# in ra đẹp, dễ đọc
# print(json.dumps(data["products"]["products"][0], indent=2))
# print(json.dumps(data["carts"]["carts"][0], indent=2))
# print(json.dumps(data["users"]["users"][0], indent=2))