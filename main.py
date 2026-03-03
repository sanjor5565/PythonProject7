import fastapi
from mysite.api import user, category, subCategory, auth, Product
import uvicorn
from mysite.admin.setup import setup_admin


shop_app = fastapi.FastAPI()
shop_app.include_router(user.user_router)
shop_app.include_router(category.category_router)
shop_app.include_router(subCategory.subCategory_router)
shop_app.include_router(auth.auth_router)
shop_app.include_router(Product.product_router)
setup_admin(shop_app)

if __name__ == '__main__':
    uvicorn.run(shop_app, host="127.0.0.1", port=8000)
