
from utils.reply import reply
from utils.error_code import ErrorCode




"""
    排序算法
"""
def algo_sort():
    products = [
        {"id": 1, "name": "商品1", "price": 99.9},
        {"id": 2, "name": "商品2", "price": 199.9}
    ]

    return reply(data={"products": products})
