from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import config  # DATABASE_URL 配置
# 创建引擎
engine = create_engine(config.DATABASE_URL, echo=False)
# 定义 Base
Base = declarative_base()
# 创建会话
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
# ⚠️ 导入模型类，保证 Base.metadata 知道所有表
import data.UserData as userdata
# 创建表（只在 DataInit.py 执行一次）
Base.metadata.create_all(bind=engine)

def get_db_session():
    db_session = SessionLocal()
    try:
        yield db_session
    finally:
        db_session.close()
# if __name__ == "__main__":
#     db = SessionLocal()

#     # 测试插入
#     new_user = UserData.AddUser(db, "user3", "user3@example.com", "123456155")
#     print(UserData.CheckUser(db, "user3").email)
