from fastapi import APIRouter , Depends, HTTPException, status #  导入FastAPI相关模块
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm #  导入OAuth2认证相关模块
from pydantic import BaseModel #  导入Pydantic数据验证模块
from datetime import timedelta #  导入日期时间处理模块
from typing import Optional #  导入可选类型提示
from sqlalchemy.orm import Session  # 添加这一行导入Session类型

import data.DataBase as DataBase
import config as config
import api.commion as commion
router = APIRouter()

# OAuth2PasswordBearer会创建一个依赖项来验证令牌
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


# 定义用户模型 """用户数据模型定义使用Pydantic进行数据验证和序列化"""
class User(BaseModel):
    username: str #  用户名，必填字段
    email: Optional[str] = None #  电子邮件，可选字段
    password: str #  密码，必填字段


# 获取用户信息
def get_user(db, username: str):
    user = DataBase.userdata.CheckUser(db,username)
    if user:
        return User(
            username=user.username,
            email=user.email,
            password=user.password
        )

# 验证用户是否有效
def authenticate_user(db, username: str, password: str):
    user = get_user(db, username)
    if not user:
        return False
    if not user.password == commion.fake_hash_password(password):
        return False
    return user
    


# 登录并获取Token的路由
@router.post("/login",response_model=dict)
async def login(form_data: OAuth2PasswordRequestForm = Depends(),db_session: Session=Depends(DataBase.get_db_session)):
    user = authenticate_user(db_session,form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = commion.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer","code":200}

