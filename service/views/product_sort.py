from ..logic import sort_logic

# route
async def product_sort():

    result = sort_logic.algo_sort()
    return result