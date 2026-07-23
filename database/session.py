from sqlmodel import SQLModel, Session, create_engine

# Database URL for PostgreSQL running in Docker
# Format: postgresql://<POSTGRES_USER>:<POSTGRES_PASSWORD>@localhost:5432/<POSTGRES_DB>
DATABASE_URL = "postgresql://user:password@localhost:5432/bookstore_db"

engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session