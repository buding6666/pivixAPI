host = '127.0.0.1'      #  主机地址
port = 8010             #  端口号


SECRET_KEY = "your_secret_key"          #  JWT密钥
ALGORITHM = "HS256"                     #  使用的加密算法
ACCESS_TOKEN_EXPIRE_MINUTES = 30        #  访问令牌过期时间（分钟）


# 数据库配置
DB_USER = "pixiv"             # 数据库用户名
DB_PASSWORD = "pixiv666"      # 数据库密码
DB_HOST = "43.167.234.120"    # 数据库地址，不要 http://
DB_PORT = 3306                # MySQL 默认端口
DB_NAME = "pixiv"             # 数据库名称

# 连接字符串
DATABASE_URL = f"mysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"