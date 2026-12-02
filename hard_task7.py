from fastapi import Depends, FastAPI
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session


# Подключение к базе данных SQLite
engine = create_engine(
    "sqlite:///./api.db",
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# Создание модели пользователя
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)


# Создание таблицы, если её ещё нет
Base.metadata.create_all(bind=engine)

app = FastAPI()


# Модель для получения имени пользователя
class UserCreate(BaseModel):
    name: str


# Подключение к базе данных для запросов
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# Получение всех пользователей
@app.get("/users")
def read_users(db: Session = Depends(get_db)):
    users = db.query(User).all()

    return [
        {"id": user.id, "name": user.name}
        for user in users
    ]


# Добавление нового пользователя
@app.post("/users")
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    new_user = User(name=user_data.name)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"id": new_user.id, "name": new_user.name}