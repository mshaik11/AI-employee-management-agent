from fastapi import APIRouter

from app import schemas
from app.agent.executor import execute_prompt


router = APIRouter(
    prefix="/agent",
    tags=["AI Agent"]
)


@router.post("/execute")
def execute_agent(request: schemas.AgentRequest):

       result = execute_prompt(
        user_prompt=request.prompt,
        allow_writes=request.execute,
        confirm_delete=request.confirm_delete
    )
       return result
 