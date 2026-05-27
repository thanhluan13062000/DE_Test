from src.utils.logger import logger

def transform_product(raw: dict) -> list:
    result = [
        {
            "id": p["id"],
            "title": p["title"],
            "category": p["category"],
            "price": p["price"],
            "discount_percentage": p["discountPercentage"],
            "rating": p["rating"],
            "stock": p["stock"],
            "brand": p.get("brand", None),
        }
        for p in raw["products"]
    ]
    logger.info(f"Transform products: {len(result)} dòng")
    return result

def transform_cart(raw:dict)->list:
    result = []
    for cart in raw["carts"]:
        for product in cart["products"]:
            result.append(
                {
                    "cart_id":cart["id"],
                    "user_id":cart["userId"],
                    "product_id":product["id"],
                    "title":product["title"],
                    "price"    : product["price"],
                    "quantity" : product["quantity"],
                    "total"    : product["total"],
                    "discount_percentage":product["discountPercentage"],
                    "discount_total":product["discountedTotal"],
                }
            )
    logger.info(f"Transform carts: {len(result)} dòng")
    return result


def transform_users(raw: dict) -> list:
    result = [
        {
            "id"        : u["id"],
            "first_name": u["firstName"],
            "last_name" : u["lastName"],
            "age"       : u["age"],
            "gender"    : u["gender"],
            "email"     : u["email"],
            "phone"     : u["phone"],
            "city"      : u["address"]["city"],
            "country"   : u["address"]["country"],  
        }
        for u in raw["users"]
    ]
    logger.info(f"Transform users: {len(result)} dòng")
    return result