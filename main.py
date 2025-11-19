from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.v1 import router as api_v1_router
from plugins import load_plugins

from contextlib import asynccontextmanager
from fastapi.routing import APIRoute

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动前事件
    yield  # yield 之前是启动前，之后是启动后
    # 确保在 yield 之后打印路由
    print("=== Registered Routes ===")
    for route in app.routes:
        if isinstance(route, APIRoute):
            print(route.path, list(route.methods))

    print("=== Registered Routes ===")
    for route in app.routes: 
        if isinstance(route, APIRoute):
            print(route.path, list(route.methods))


app = FastAPI(title="CRM后台", lifespan=lifespan)

app.include_router(api_v1_router, prefix="/api/v1")
app.mount("/files", StaticFiles(directory="app/uploads"), name="files")
 
# 自动加载 plugins 目录下所有插件
load_plugins(app)
