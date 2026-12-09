from fastapi.responses import JSONResponse
from app.contracts.errors import DomainError

def domain_response(error):
    status=404 if error.code=='NotFound' else 409 if error.code in ('DatabaseBusy','RevisionConflict','StalePreview','LinkedDishConflict','IdempotencyConflict','UnsafeUndo','AlreadyUndone') else 503 if error.code in ('ModelUnavailable','Timeout','PlanningBudgetExceeded') else 422
    return JSONResponse(status_code=status,content={'error':{'code':error.code,'message':error.message},'trace':error.trace})
