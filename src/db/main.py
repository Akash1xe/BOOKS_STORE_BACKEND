from sqlmodel import create_engine , text,SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine
from src.config import Config
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker



engine=AsyncEngine(
    create_engine (
   url=Config.DATABASE_URL , # getting the database url from the config file that we created config object like config = Setting()
   echo=True  # this will help us to see the sql queries in the console
   
   ))


#now we create the function that connect DB
 
async def init_db():
    async with engine.begin() as conn:
       from src.books.models import Book  #importing the book model to create the table in the database
       
       await conn.run_sync(SQLModel.metadata.create_all)  # this will create all the tables in the database
       

      
async def get_session()->AsyncSession:  #-> this is used to specify the return type of the function
    session=sessionmaker(
        engine,class_=AsyncSession,expire_on_commit=False
    )
    async with session() as session:
        yield session
