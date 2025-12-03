from sqlmodel import Field, Session, SQLModel, create_engine, select


class Book(SQLModel, table=True):
    id: int | None = Field(primary_key=True)
    title: str = Field(index=True)
    author: str
    year: str | None = Field(default=None)
    isbn: str | None = Field(default=None)
    available: bool | None = Field(default=True)




