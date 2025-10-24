import uvicorn
from fastapi import FastAPI
from service import urls

# 创建FastAPI应用实例，并配置文档
app = FastAPI(
    title="Service Interface API",
    description="服务接口API文档",
    version="1.0.0",
    docs_url="/docs",  # 指定Swagger UI文档的URL路径
    redoc_url="/redoc",  # 指定ReDoc文档的URL路径
)


app.include_router(urls.router)

if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000)






















# class StandardResponse(BaseModel):
#     code: int
#     data: Dict[str, Any] = {}
#     message: str
#
# @app.get("/")
# async def root():
#     return {"message": "Hello World"}
#
# @app.get("/hello/{name}")
# async def say_hello(name: str):
#     return {"message": f"Hello {name}"}
#
# @app.get("/api/info", response_model=StandardResponse)
# async def get_info():
#     return StandardResponse(
#         code=200,
#         data={"version": "1.0", "name": "test-api", "status": "running"},
#         message="操作成功"
#     )
#
#
