from fastapi import APIRouter

router = APIRouter(prefix="/only-testing", tags=["Testing"])

@router.get("")
def return_dummy_test():
    return {"status" : "ok", "batch" : "FDE", "version" : "1"}