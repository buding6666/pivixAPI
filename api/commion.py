import hashlib
import jwt #  导入JWT处理库
from datetime import datetime, timedelta #  导入日期时间处理模块
from typing import Optional #  导入可选类型提示

import config #  导入配置文件



# 用于验证用户名和密码 """密码哈希函数在实际应用中，应使用安全的密码哈希算法如bcrypt"""
def fake_hash_password(password: str):
    return hashlib.md5(password.encode()).hexdigest() # 返回哈希后的密码


# 生成访问令牌
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, config.SECRET_KEY, algorithm=config.ALGORITHM)
    return encoded_jwt