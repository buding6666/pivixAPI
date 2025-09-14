import config as config
import uvicorn
from fastapi import FastAPI
from api.Login import router as login_router
from api.SignUp import router as signup_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI() #  创建FastAPI应用实例

# 允许的前端来源
origins = [
    "http://localhost:5174",   # Vite 本地开发环境
    "http://127.0.0.1:5174"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # 允许的来源
    allow_credentials=True,      # 允许携带 Cookie
    allow_methods=["*"],         # 允许的请求方法：GET, POST, PUT, DELETE...
    allow_headers=["*"],         # 允许的请求头
)

# 注册路由
app.include_router(login_router)
app.include_router(signup_router)


if __name__ == '__main__':
    uvicorn.run(app='main:app', host=config.host, port=config.port, reload=True)
