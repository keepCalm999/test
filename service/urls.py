from . import views
from fastapi import APIRouter

router = APIRouter(prefix='/algo')

# 添加商品排序路由示例
router.add_api_route('/product_sort', views.product_sort, methods=['POST'])

router.add_api_route('/commission_cal', views.product_sort, methods=['POST'])

