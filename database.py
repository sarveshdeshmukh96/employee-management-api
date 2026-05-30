from sqlalchemy import create_engine

DATABASE_URL = "mysql+pymysql://root:yourpassword@localhost:3306/employee_api"

engine = create_engine(
    DATABASE_URL,
    echo=True
)