from contextlib import asynccontextmanager
from datetime import date
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from typing import Literal
from fastapi import FastAPI,Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import Field
from app.bootstrap import build
from app.contracts.common import Contract
from app.contracts.errors import DomainError,require
from app.contracts.inventory import Preferences
from app.contracts.recipes import Recipe,IngredientLine
from app.contracts.planning import Plan
from app.contracts.cooking import CookingSelection,Confirm
from app.api_errors import domain_response

class StockEdit(Contract):
    line:IngredientLine
    version:int=Field(ge=0)
    remove:bool=False
    add:bool=False
class RecipeSave(Contract):
    recipe:Recipe
    expected:int=Field(ge=0)
    confirmed:Literal[True]
class PlanSave(Contract):
    draft:Plan
    expected:int=Field(ge=0)
    confirmed:Literal[True]
class ImportSource(Contract):
    source:str=Field(min_length=1,max_length=2000)
    text:str|None=Field(default=None,max_length=2*1024*1024)
class Proposal(Contract):
    prompt:str=Field(default='',max_length=2000)
    start_date:date
class Archive(Contract):
    expected:int=Field(ge=1)
    confirmed:Literal[True]
class Undo(Contract):
    event_id:str

def create_app(services=None):
    @asynccontextmanager
    async def lifespan(app):
        app.state.services=services or build()
        yield
    api=FastAPI(title='Local Cooking Assistant',version='0.1.0',lifespan=lifespan)
    api.mount('/assets/food',StaticFiles(directory=Path(__file__).resolve().parents[1]/'assets'/'food'),name='food-assets')
    def svc(request):return request.app.state.services
    @api.middleware('http')
    async def local_boundary(request,call_next):
        origin=request.headers.get('origin')
        if origin and origin not in ('http://localhost:8501','http://127.0.0.1:8501'):
            return JSONResponse(status_code=403,content={'error':{'code':'OriginRejected','message':'Only the local application origin is allowed.'}})
        return await call_next(request)
    @api.exception_handler(DomainError)
    async def domain(request,error):return domain_response(error)
    @api.exception_handler(RequestValidationError)
    async def invalid(request,error):
        return JSONResponse(status_code=422,content={'error':{'code':'InvalidInput','message':'Correct invalid or missing request fields.','fields':[{'path':list(e['loc']),'type':e['type']} for e in error.errors()]}})
    @api.exception_handler(Exception)
    async def unexpected(request,error):
        return JSONResponse(status_code=500,content={'error':{'code':'InternalError','message':'Request could not complete. No success is assumed; retry a confirmed action with its original ID.'}})
    @api.get('/health')
    def health():return {'status':'ready','scope':'localhost single profile'}
    @api.get('/preferences')
    def preferences(request:Request):return svc(request).preferences.read()
    @api.put('/preferences')
    def save_preferences(body:Preferences,request:Request):return svc(request).preferences.save(body)
    @api.get('/inventory')
    def inventory(request:Request):return svc(request).inventory.read()
    @api.post('/inventory/edits')
    def stock_edit(body:StockEdit,request:Request):return svc(request).inventory.edit(body.line,body.version,body.remove,body.add)
    @api.get('/recipes/coverage')
    def coverage(request:Request):return svc(request).recipes.coverage()
    @api.get('/recipes')
    def search(request:Request,query:str='',meal:Literal['breakfast','lunch','dinner']|None=None,cuisine:Literal['Chinese','Western']|None=None,include_unreviewed:bool=False):
        if include_unreviewed:return svc(request).recipes.all_records()
        return svc(request).recipes.search(query,meal,cuisine)
    @api.get('/recipes/{id}')
    def recipe(id:str,request:Request,revision:int|None=None):return svc(request).recipes.get(id,revision)
    @api.post('/recipe-import-previews')
    async def import_preview(body:ImportSource,request:Request):
        return svc(request).recipes.preview_text(body.text,body.source) if body.text is not None else await svc(request).recipes.preview_import(body.source)
    @api.post('/recipes')
    def save_recipe(body:RecipeSave,request:Request):return svc(request).recipes.save(body.recipe,body.expected)
    @api.post('/recipe-variant-previews')
    def variant_preview(body:Recipe,request:Request):
        require(bool(body.base_revision),'InvalidInput','Variant must identify its base recipe revision.')
        return {'draft':body.model_copy(update={'provenance':body.provenance.model_copy(update={'reviewed':False})}),'review_required':True}
    @api.post('/recipe-variant-approvals')
    def approve_variant(body:RecipeSave,request:Request):
        require(bool(body.recipe.base_revision),'InvalidInput','Variant base revision required.')
        return svc(request).recipes.save(body.recipe,body.expected)
    @api.post('/recipes/{id}/archive')
    def archive(id:str,body:Archive,request:Request):return svc(request).recipes.archive(id,body.expected)
    @api.get('/plans')
    def plans(request:Request):return svc(request).planning.list()
    @api.get('/plans/{id}')
    def plan(id:str,request:Request):return svc(request).planning.get(id)
    @api.post('/plan-proposals')
    async def propose(body:Proposal,request:Request):return await svc(request).planner.propose(body.prompt,body.start_date.isoformat())
    @api.post('/plans/{id}/remaining-proposals')
    async def remaining(id:str,body:Proposal,request:Request):
        p=svc(request).planning.get(id)
        return await svc(request).planner.propose(body.prompt,body.start_date.isoformat(),existing=p)
    @api.post('/plan-change-previews')
    def plan_preview(body:Plan,request:Request):return svc(request).planning.preview_change(body)
    @api.post('/plan-saves')
    def plan_save(body:PlanSave,request:Request):return svc(request).planning.save(body.draft,body.expected)
    @api.post('/shopping-previews')
    def shopping(body:Plan,request:Request):return svc(request).planning.shopping(body)
    @api.post('/cooking-previews')
    def cooking(body:CookingSelection,request:Request):return svc(request).cooking.preview(body)
    @api.post('/cooking-confirmations')
    def confirm(body:Confirm,request:Request):
        require(body.action=='cook','InvalidInput','Use the cooking action at this endpoint.')
        return svc(request).cooking.confirm(body)
    @api.get('/cooking-events')
    def history(request:Request):return svc(request).cooking.history()
    @api.get('/command-outcomes/{id}')
    def outcome(id:str,request:Request):return svc(request).cooking.outcome(id)
    @api.post('/undo-previews')
    def undo_preview(body:Undo,request:Request):return svc(request).cooking.preview_undo(body.event_id)
    @api.post('/undo-confirmations')
    def undo(body:Confirm,request:Request):
        require(body.action=='undo','InvalidInput','Use the undo action at this endpoint.')
        return svc(request).cooking.confirm(body)
    return api

app=create_app()
