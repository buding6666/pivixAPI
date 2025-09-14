from fastapi import APIRouter , Depends, HTTPException, status#  导入FastAPI相关模块
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm #  导入
from fastapi.responses import JSONResponse
from pydantic import BaseModel #  导入Pydantic数据验证模块
from typing import Optional #  导入可选类型提示
from sqlalchemy.orm import Session  # 添加这一行导入Session类型

import api.commion as commion
import config as config
import data.DataBase as DataBase
router = APIRouter()

class SignupResponse(BaseModel):
    code: str
    
def use_add(db, username, password):
    user = DataBase.userdata.CheckUser(db, username)
    if user:
        return False
    else:
        password = commion.fake_hash_password(password)
        DataBase.userdata.AddUser(db, username=username, password=password)
        return True
    signup
@router.post("/signup",response_model=SignupResponse)
async def signup(form_data: OAuth2PasswordRequestForm = Depends(),db_session: Session=Depends(DataBase.get_db_session)):
    suer_status = use_add(db_session, form_data.username, form_data.password)
    if not suer_status :
        #用户名存在
        return  JSONResponse(
                            content={
                                "code": "401",
                                "message": "Username already exists",
                            })
    return {"code": "200",}