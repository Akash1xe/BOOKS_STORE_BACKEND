from sqlmodel import SQLModel, Field
from sqlalchemy import Column   # <-- FIXED: use SQLAlchemy Column
import sqlalchemy.dialects.postgresql as pg
from datetime import datetime, date
import uuid


class Book(SQLModel, table=True):
    __tablename__="books"
    id: uuid.UUID = Field(sa_column=Column(  #all of these jus just because we are makeing primarykey as uuid
        pg.UUID(as_uuid=True),
        nullable=False,
        primary_key=True,
        default=uuid.uuid4
    )
    )
    title:str
    author:str
    publisher:str
    publish_date:date
    page_count:int
    language :str
    created_at:datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at:datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))

    def __repr__(self):
        return f"Book(title={self.title}, author={self.author}, publisher={self.publisher}, publish_date={self.publish_date}, page_count={self.page_count}, language={self.language})"
