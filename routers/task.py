from fastapi import APIRouter, status, HTTPException, Depends
from typing import Annotated

from schemas.task import STaskAdd, STask
from database import SessionDep
from repository.tasks import TaskRepository

router = APIRouter(
    prefix="/tasks",
    tags=["Задачи"]
)


@router.post("", response_model=STask, status_code = status.HTTP_201_CREATED)
async def create_task(task: STaskAdd, session: SessionDep):
    # Вся логика сохранения ушла в репозиторий.
    # Роутер просто передает данные и ждет результат.
    task_model = await TaskRepository.add_one(task, session)
    return task_model



@router.get("")
async def get_task(session: SessionDep): # task_id: int
    # Роутер не знает, как выполняется поиск (SQL? Файл? API?).
    # Ему нужен просто список задач.
    tasks = await TaskRepository.find_all(session)
    return tasks

@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id:int, session: SessionDep):
    await TaskRepository.delete_one(task_id, session)
    