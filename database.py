from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# DATABASE_URL = "mysql+pymysql://root:root@localhost/student_management3"
# DATABASE_URL = "postgresql+psycopg2://student_management_ip0i_user:vS5mnE6ZH8TdigmRepD0qU3Wm8rOfo2o@dpg-dcce1u0ae00c739dtdsg-a.virginia-postgres.render.com/student_management_ip0i"
engine = create_engine(DATABASE_URL)    
sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()