from sqlalchemy import Column, Integer, String
from data.DataBase import Base  # 统一的Base

# 4. 定义表
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=True)
    password = Column(String(100), nullable=False)


#增
def AddUser(db_session,username='', email=None, password=''):
    user = User(username=username, email=email, password=password)          #实例化
    db_session.add(user)                                                    #添加到session
    db_session.commit()                                                     #提交
    db_session.refresh(user)                                                #刷新   
    return user
#删
def DeleteUser(db_session,username):
    pass
#改
def ChangeUser(db_session,username):
    pass
#查
def CheckUser(db_session,username):
    return db_session.query(User).filter(User.username == username).first()
