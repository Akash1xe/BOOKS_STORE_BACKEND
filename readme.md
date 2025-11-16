
Install sql asyncpg for postgres connection 

Install pydantic settings // this is for the src.config.py file where we are importing BASESETTING i believe this will help to read the .env file 

Terminal python type 
And then  from src.config import Settings
>>> settings = Settings()
>>> print(settings.DATABASE_URL)

Then this will be printed 


postgresql+asyncpg://postgres:akash@localhost:5432/BOOKLY

>> now install sqlmodel for database connection it also depend on the sqlalchemy
pip install sqlmodel

>> the DB FOLDER  THAT WE CREATED NOW
*this folder will contain the db connecion logic 
*creating the session also and etc 

>> in models.py file that we created now inside the books folder is containg the sql model and note other mmodel are different that is pydantic model 
