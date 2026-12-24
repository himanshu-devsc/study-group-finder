from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from sqlmodel import Field, Session, SQLModel, create_engine, select

engine = create_engine(
    "sqlite:///studygroups.db", connect_args={"check_same_thread": False}
)


class GroupCreate(SQLModel):
    name: str = Field(min_length=1, max_length=80)
    module: str = Field(min_length=1, max_length=80)


class Group(GroupCreate, table=True):
    id: int | None = Field(default=None, primary_key=True)


def get_session():
    with Session(engine) as session:
        yield session


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/groups", response_model=Group, status_code=201)
def create_group(data: GroupCreate, session: Session = Depends(get_session)):
    group = Group.model_validate(data)
    session.add(group)
    session.commit()
    session.refresh(group)
    return group


@app.get("/groups", response_model=list[Group])
def list_groups(session: Session = Depends(get_session)):
    return session.exec(select(Group)).all()
