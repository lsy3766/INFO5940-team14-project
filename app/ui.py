"""Recipe-first local UI: discover, choose, plan, then explicitly confirm cooking."""
from app.quantity_display import display_amount, display_lines
import copy
import json
from datetime import date,timedelta
from decimal import Decimal, ROUND_HALF_UP
from uuid import uuid4
from html import escape
import httpx
import streamlit as st
from app.ui_components import apply_style,photo,skeleton_html

API='http://127.0.0.1:8000'


def call(method,path,body=None):
    waiting=st.empty() if method=='POST' and (path=='/plan-proposals' or 'remaining-proposals' in path or path=='/recipe-import-previews') else None
    if waiting is not None:waiting.html(skeleton_html('Checking your recipes and putting things together…',3 if path=='/recipe-import-previews' else 5))
    try:
        with httpx.Client(base_url=API,timeout=125,trust_env=False) as client:
            r=client.request(method,path,json=body)
        data=r.json()
        if r.is_error:
            if data.get('trace'):st.session_state['trace']=data['trace']
            error=data.get('error',{})
            st.error(error.get('message','Request failed.'))
            if error.get('fields'):st.caption('Check fields: '+', '.join(str(x['path']) for x in error['fields']))
            return None
        return data
    except (httpx.HTTPError,ValueError):
        st.error('The local application did not return a confirmed result. Check that the backend is running. For an uncertain cooking or undo action, retry with the same request ID.')
        return None
    finally:
        if waiting is not None:waiting.empty()

def dump_lines(lines):
    return [{'ingredient':x['ingredient'],'amount':str(x['amount']),'unit':x['unit']} for x in lines]

def compact_amount(value):
    amount=Decimal(str(value))
    rounded=amount.quantize(Decimal('0.001'),rounding=ROUND_HALF_UP)
    if amount and not rounded:return format(amount,'.2E')
    return format(rounded,'f').rstrip('0').rstrip('.') if rounded else '0'


def actual_editor_lines(lines,whole_counts=False):
    rows=dump_lines(lines)
    for row in rows:
        value=Decimal(row['amount'])
        if whole_counts and row['unit']=='count' and value!=value.to_integral_value():
            row['amount']=str(max(1,int(value.to_integral_value(rounding=ROUND_HALF_UP))))
        else:row['amount']=compact_amount(value)
    return rows


def label_recipe(r):return r['title']

def changed(draft):
    result=copy.deepcopy(draft)
    result['draft_id']=uuid4().hex
    result['permissions']=[]
    return result

def recipe_review_form(seed=None):
    seed=seed or {};key=st.session_state.setdefault('recipe-review-key',uuid4().hex)
    st.subheader('Review an attributed recipe')
    st.caption('Every amount, source permission, serving and classification must be checked. This form does not infer missing values.')
    title=st.text_input('Recipe title',value=seed.get('title',''),key='review-title-'+key)
    source=st.text_input('Source URL or source attribution',value=seed.get('provenance',{}).get('source',''),key='review-source-'+key)
    evidence=st.text_area('Permission and attribution evidence',value=seed.get('provenance',{}).get('permission_evidence',''),key='review-permission-'+key)
    servings=st.number_input('Base servings',1,10,value=seed.get('base_servings',1),step=1,key='review-servings-'+key)
    minutes=st.number_input('Total preparation and cooking minutes',1,20000,value=seed.get('minutes',30),key='review-time-'+key)
    ingredients=st.data_editor(dump_lines(seed.get('ingredients',[])) or [{'ingredient':'','amount':'','unit':'g'}],num_rows='dynamic',key='review-ingredients-'+key,width='stretch')
    instructions=st.text_area('Instructions (one step per line)',value='\n'.join(seed.get('instructions',[])),key='review-steps-'+key)
    meals=st.multiselect('Suitable meals',['breakfast','lunch','dinner'],default=seed.get('meals',[]),key='review-meals-'+key)
    cuisine=st.selectbox('Cuisine group',['Chinese','Western'],index=0 if seed.get('cuisine')=='Chinese' else 1,key='review-cuisine-'+key)
    role=st.selectbox('Dish role',['main','side'],index=0 if seed.get('role','main')=='main' else 1,key='review-role-'+key)
    family=st.text_input('Main-dish family identifier',value=seed.get('family',''),key='review-family-'+key,help='Use the same identifier for variants of the same main dish.')
    reviewed=st.checkbox('I reviewed completeness, source-use permission and all proposed changes',key='review-confirm-'+key)
    if st.button('Save reviewed recipe or variant',key='recipe-save',disabled=not reviewed):
        original=st.session_state.get('recipe-original')
        variant=bool(original)
        record={'id':uuid4().hex,'revision':1,'title':title,'base_servings':int(servings),'ingredients':list(ingredients),'instructions':[x.strip() for x in instructions.splitlines() if x.strip()],
                'meals':meals,'cuisine':cuisine,'minutes':int(minutes),'role':role,'family':family,'provenance':{'source':source,'retrieved':date.today().isoformat(),'permission_evidence':evidence,'reviewed':True},'archived':False,'base_revision':f"{original['id']}:{original['revision']}" if variant else None}
        result=call('POST','/recipe-variant-approvals' if variant else '/recipes',{'recipe':record,'expected':0,'confirmed':True})
        if result:
            st.toast('Reviewed recipe saved.');st.session_state.pop('recipe-seed',None);st.session_state.pop('recipe-original',None);st.session_state['recipe-review-key']=uuid4().hex;st.rerun()

def preferences_page(recipes):
    st.header('Preferences')
    st.caption('Set diners, excluded ingredients and meal times.')
    prefs=call('GET','/preferences')
    if prefs is None:return
    names=sorted({x['ingredient'] for r in recipes for x in r['ingredients']}|set(prefs['exclusions']))
    with st.form('preferences-form'):
        diners=st.number_input('Usual number of diners',1,10,value=prefs['diners'],step=1,key='preferences-diners')
        exclusions=st.multiselect('Excluded ingredient identities',names,default=prefs['exclusions'],key='preferences-exclusions')
        st.caption('Matching uses exact reviewed ingredient identities. This application does not guarantee allergy safety or infer ingredient synonyms.')
        times={meal:st.number_input(meal.capitalize()+' time budget (minutes)',1,1440,value=prefs[meal+'_minutes'],key='preferences-'+meal) for meal in ['breakfast','lunch','dinner']}
        if st.form_submit_button('Save preferences'):
            result=call('PUT','/preferences',dict(prefs,diners=int(diners),exclusions=exclusions,**{m+'_minutes':int(v) for m,v in times.items()}))
            if result:st.toast('Preferences saved.');st.rerun()

def manage_recipes_page(recipes):
    st.header('Manage recipes')
    st.caption('Import recipes and review their sources.')
    archived=st.session_state.pop('recipe-archive-success',None)
    if archived:
        st.success(archived)
        st.session_state['recipe-archive-review']=False
        st.session_state.pop('recipe-selection',None)
    query=st.text_input('Search titles and ingredients',key='recipe-query')
    found=[r for r in recipes if not r.get('archived',False) and query.casefold() in (r['title']+' '+' '.join(x['ingredient'] for x in r['ingredients'])).casefold()]
    if found:
        selected=st.selectbox('Choose recipe',found,format_func=label_recipe,key='recipe-selection');show_recipe(selected)
        if st.button('Prepare a substitution variant',key='recipe-variant'):
            st.session_state['recipe-seed']=selected;st.session_state['recipe-original']=selected;st.session_state['recipe-review-key']=uuid4().hex;st.rerun()
        if st.checkbox('I want to archive this recipe; history will remain',key='recipe-archive-review'):
            if st.button('Archive selected recipe',key='recipe-archive'):
                if call('POST',f"/recipes/{selected['id']}/archive",{'expected':selected['revision'],'confirmed':True}):
                    st.session_state['recipe-archive-success']='"'+selected['title']+'" has been archived.'
                    st.rerun()
    else:
        st.info('No matching recipes.' if query else 'No active recipes. Import a recipe below.')
    with st.expander('Import from a supported URL or attributed source text'):
        source=st.text_input('Recipe source',key='import-source',help='Supported URL source: Polish Wikibooks. Other sources can be pasted for explicit review.')
        text=st.text_area('Pasted source text (optional)',key='import-text')
        if st.button('Read source for review',key='import-preview'):
            result=call('POST','/recipe-import-previews',{'source':source,'text':text or None})
            if result:
                st.session_state['import-evidence']=result;st.info('Source read. Complete the review fields below before saving.')
                candidates=result.get('candidates',[])
                if candidates:
                    original=candidates[0]
                    st.write('Source title: '+str(original.get('name','Untitled')))
                    st.write('Source ingredient wording:');st.write(original.get('recipeIngredient',[]))
                    st.write('Source method wording:');st.write(original.get('recipeInstructions',[]))
                st.session_state['recipe-seed']={'provenance':{'source':source}}
                st.session_state.pop('recipe-original',None);st.session_state['recipe-review-key']=uuid4().hex
        evidence=st.session_state.get('import-evidence')
        if evidence:
            for finding in evidence['findings']:st.caption(finding)
            if evidence['pasted_text']:st.text(evidence['pasted_text'][:6000])
    recipe_review_form(st.session_state.get('recipe-seed'))

def show_recipe(recipe):
    photo(recipe)
    st.subheader(recipe['title'])
    st.caption(f"{recipe['minutes']} minutes · {recipe['cuisine']} · serves {recipe['base_servings']}")
    ingredients,method=st.tabs(['Ingredients','Method'])
    with ingredients:
        for line in recipe['ingredients']:
            a,b=st.columns([3,1]);a.write(line['ingredient'].capitalize());b.write(display_amount(line['amount'])+' '+line['unit'])
    with method:
        for n,step in enumerate(recipe['instructions'],1):
            if n==1 and step.startswith('Use this approved adaptation'):continue
            st.write(f'{n-1}. {step}')
    with st.expander('Source, credit and reviewed changes'):
        provenance=recipe['provenance']
        st.markdown(f"[Original source]({provenance['source']})")
        if provenance.get('credit'):st.caption(provenance['credit'])
        if provenance.get('history'):st.markdown(f"[Source authors and history]({provenance['history']})")
        if provenance.get('license')=='CC-BY-SA-4.0':st.markdown('[Recipe data: CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)')
        if provenance.get('changes'):st.caption(provenance['changes'])
        st.caption('Images are AI illustrations, not source photographs. Check exclusions against the reviewed ingredients.')


def set_view(view):
    st.session_state['view']=view
    st.session_state['scroll-top']=True


def fresh_plan(start=None):
    return {'id':uuid4().hex,'revision':1,'draft_id':uuid4().hex,'start_date':(start or date.today()).isoformat(),
            'permissions':[],'slots':[{'day':day,'meal':meal,'dishes':[],'skipped':False,'minutes':None} for day in range(5) for meal in ['breakfast','lunch','dinner']]}


def get_draft():
    if 'draft' not in st.session_state:st.session_state['draft']=fresh_plan()
    return st.session_state['draft']


def edit_draft():
    draft=changed(get_draft());st.session_state['draft']=draft;st.session_state['draft-dirty']=True
    return draft


def go_cook(recipe,link=None,servings=None):
    st.session_state['cook-target']=recipe['id'];st.session_state['cook-target-link']=link
    st.session_state['cook-target-servings']=servings or recipe.get('base_servings',1)
    for key in ['cook-context','cook-estimate','cook-preview','cook-servings','cook-recipe','cook-links']:
        st.session_state.pop(key,None)
    set_view('Cooking')


@st.dialog('Choose a place in your plan',width='small')
def add_dialog(recipe):
    st.markdown('**'+recipe['title']+'**')
    draft=get_draft();start=date.fromisoformat(draft['start_date']);target=st.session_state.get('add-target',(0,recipe['meals'][0]))
    day=st.selectbox('Day',list(range(5)),index=target[0],format_func=lambda d:(start+timedelta(days=d)).strftime('%a, %b %d'),key='add-day')
    meals=recipe['meals'];meal=st.selectbox('Meal',meals,index=meals.index(target[1]) if target[1] in meals else 0,format_func=str.capitalize,key='add-meal')
    prefs=call('GET','/preferences') or {'diners':1}
    diners=int(st.number_input('People sharing this dish',1,10,value=prefs['diners'],step=1,key='add-diners'))
    st.caption('Adds to an unsaved plan. Your pantry stays exactly as it is.')
    if st.button('Add to this meal',key='add-confirm',type='primary',width='stretch'):
        draft=edit_draft();slot=next(s for s in draft['slots'] if s['day']==day and s['meal']==meal)
        slot['skipped']=False
        slot['dishes'].append({'id':uuid4().hex,'revision':1,'recipe_id':recipe['id'],'recipe_revision':recipe['revision'],'servings':diners,'state':'outstanding','annotation':'','event_id':None})
        st.session_state['flash']=f"Added {recipe['title']} to {(start+timedelta(days=day)).strftime('%A')} {meal}."
        st.rerun()


@st.dialog('Recipe details',width='large')
def recipe_dialog(recipe):
    show_recipe(recipe)
    a,b=st.columns(2)
    if a.button('Add to my plan',key='detail-add',type='primary',width='stretch'):
        st.session_state['open-add']=recipe['id'];st.rerun()
    if b.button('Cook this dish',key='detail-cook',width='stretch'):
        go_cook(recipe,servings=(call('GET','/preferences') or {'diners':1})['diners']);st.rerun()


def food_description(recipe):
    """Short ingredient-grounded copy; no invented taste or dietary claims."""
    if recipe['title']=='Kung Pao chicken':
        return 'Chicken with garlic, soy sauce and rice.'
    staples={'salt','water','sugar','vegetable oil','cooking oil','black pepper'}
    names=[x['ingredient'] for x in recipe['ingredients'] if x['ingredient'].casefold() not in staples][:3]
    return ('Made with '+', '.join(names)+'.') if names else 'View ingredients and cooking steps.'


def discover_page(recipes):
    st.html('<div class="brand-word">PANTRY & PLAN</div>')
    left,right=st.columns([3,1],vertical_alignment='center')
    with left:
        st.title('Discover')
        st.caption('Find a dish for your next meal.')
    draft=st.session_state.get('draft');count=sum(len(s['dishes']) for s in draft['slots']) if draft else 0
    with right:
        if st.button(f'My plan · {count} '+('dish' if count==1 else 'dishes'),key='discover-plan',width='stretch'):
            set_view('My plan');st.rerun()
    feature=next((r for r in recipes if 'dinner' in r['meals'] and r['minutes']<=45 and r['cuisine']=='Chinese'),recipes[0] if recipes else None)
    if feature:
        feature_col,actions_col=st.columns([1.75,1],gap='medium')
        with feature_col:
            with st.container(border=True,key='bento-inspiration'):
                photo(feature,hero=True)
                st.html('<div class="bento-label" style="margin-top:12px">Featured</div><div class="bento-title">'+escape(feature['title'])+'</div>')
                st.html('<div class="food-description">'+escape(food_description(feature))+'</div>')
                a,b=st.columns([2,1])
                a.caption(str(feature['minutes'])+' min')
                if b.button('Add to my plan',key='featured-add',type='primary',width='stretch'):add_dialog(feature)
        with actions_col:
            with st.container(border=True,key='bento-week'):
                st.html('<div class="bento-title">Meal plan</div><div class="bento-copy">5 days · breakfast, lunch &amp; dinner</div>')
                if st.button('Build my week',key='feature-plan-open',width='stretch',icon=':material/arrow_forward:'):set_view('My plan');st.rerun()
            with st.container(border=True,key='bento-pantry'):
                stock=call('GET','/inventory') or {'lines':[]}
                st.html('<div class="bento-title">Pantry</div><div class="bento-copy">'+str(len(stock['lines']))+' ingredients on hand</div>')
                if st.button('Open my pantry',key='feature-pantry-open',width='stretch',icon=':material/arrow_forward:'):set_view('Pantry');st.rerun()

    search,cuisine,time_filter=st.columns([3,1,1])
    query=search.text_input('Search recipes',placeholder='Search a dish or ingredient…',key='recipe-query',label_visibility='collapsed')
    group=cuisine.selectbox('Cuisine',['All cuisines','Chinese','Western'],key='discover-cuisine',label_visibility='collapsed')
    maximum=time_filter.selectbox('Time',['Any time','15 min or less','30 min or less','45 min or less'],key='discover-time',label_visibility='collapsed')
    meal=st.pills('Meal',['All meals','Breakfast','Lunch','Dinner'],default='All meals',key='gallery-meal',label_visibility='collapsed') or 'All meals'
    limit=None if maximum=='Any time' else int(maximum.split()[0])
    found=[r for r in recipes if (not query or query.casefold() in (r['title']+' '+' '.join(x['ingredient'] for x in r['ingredients'])).casefold()) and (group=='All cuisines' or r['cuisine']==group) and (meal=='All meals' or meal.lower() in r['meals']) and (limit is None or r['minutes']<=limit)]
    found.sort(key=lambda r:(r['minutes']>45,r['title']))
    st.html(f'<div class="section-line"><h2>All recipes</h2><span>{len(found)} recipes</span></div>')
    if not found:
        st.info('No matching recipes. Try a different filter, or review your ingredient exclusions in Settings.');return
    page=st.session_state.get('gallery-page',0);pages=(len(found)+8)//9;page=min(page,pages-1)
    for offset in range(0,min(9,len(found)-page*9),3):
        columns=st.columns(3,gap='medium')
        for col,recipe in zip(columns,found[page*9+offset:page*9+offset+3]):
            with col:
                with st.container(border=True,key='recipe-card-'+recipe['id']):
                    photo(recipe)
                    st.html('<div class="card-title">'+escape(recipe['title'])+'</div><div class="card-meta"><span>'+str(recipe['minutes'])+' min</span><span>·</span><span>'+escape(recipe['cuisine'])+'</span><span class="tag">'+escape(recipe['meals'][0].capitalize())+'</span></div>')
                    st.html('<div class="food-description">'+escape(food_description(recipe))+'</div>')
                    a,b,c=st.columns([1,1,1])
                    if a.button('View',key='card-view-'+recipe['id'],width='stretch'):recipe_dialog(recipe)
                    if b.button('＋ Add',key='card-add-'+recipe['id'],type='primary',width='stretch'):add_dialog(recipe)
                    if c.button('Cook',key='card-cook-'+recipe['id'],width='stretch'):
                        go_cook(recipe,servings=(call('GET','/preferences') or {'diners':1})['diners']);st.rerun()
    a,b,c=st.columns([1,3,1])
    if a.button('Previous',key='gallery-prev',disabled=page==0):st.session_state['gallery-page']=page-1;st.rerun()
    b.caption(f'Page {page+1} of {pages} · AI-generated recipe illustrations.')
    if c.button('Next recipes',key='gallery-next',disabled=page+1>=pages):st.session_state['gallery-page']=page+1;st.rerun()
    pending=st.session_state.pop('open-add',None)
    if pending:
        recipe=next((r for r in recipes if r['id']==pending),None)
        if recipe:add_dialog(recipe)


def choose_for_slot(day,meal):
    st.session_state['add-target']=(day,meal)
    st.session_state['gallery-meal']=meal.capitalize()
    set_view('Discover')


def planner_page(recipes):
    st.html('<div class="brand-word">PANTRY & PLAN</div>')
    st.title('My plan')
    st.html('<div class="hero-sub">Choose meals for five days, manually or with AI.</div>')
    saved=call('GET','/plans') or []
    if 'draft' not in st.session_state and saved:
        previous=saved[-1];draft=changed(previous);draft['revision']+=1
        st.session_state['draft']=draft;st.session_state['draft-dirty']=False
    draft=get_draft();byid={r['id']:r for r in recipes}
    top,datecol=st.columns([3,1])
    with top:
        with st.popover('Let AI plan for me',icon=':material/auto_awesome:'):
            prompt=st.text_area('What would you like this week?',placeholder='Quick breakfasts, shared dinners, a little variety…',key='plan-request',max_chars=2000)
            if st.button('Create a five-day proposal',key='plan-generate',type='primary'):
                st.session_state['ai-job']=('/plan-proposals',{'prompt':prompt,'start_date':draft['start_date']})
                st.rerun()
        if saved:
            with st.popover('Saved plans',icon=':material/bookmark:'):
                selected=st.selectbox('Open a plan',saved,format_func=lambda p:p['start_date'],key='plan-select')
                if st.button('Open this plan',key='plan-open'):
                    new=changed(selected);new['revision']+=1;st.session_state['draft']=new;st.session_state['draft-dirty']=False;st.rerun()
                if st.button('Suggest changes to remaining meals',key='plan-remaining'):
                    st.session_state['ai-job']=(f"/plans/{selected['id']}/remaining-proposals",{'prompt':'Keep resolved meals and suggest useful remaining dishes.','start_date':selected['start_date']})
                    st.rerun()
    with datecol:
        start=st.date_input('Starts on',value=date.fromisoformat(draft['start_date']),key='plan-start-'+draft['id'])
        if start.isoformat()!=draft['start_date']:draft=edit_draft();draft['start_date']=start.isoformat();st.rerun()
    pending=st.session_state.pop('ai-job',None)
    if pending:
        result=call('POST',pending[0],pending[1])
        if result:
            st.session_state['trace']=result['trace']
            if result.get('draft'):
                draft=result['draft'];st.session_state['draft']=draft;st.session_state['draft-dirty']=True
                st.toast('Your draft is ready to review.',icon=':material/check:')
            else:st.info(result['explanation'])

    st.caption('Unsaved changes' if st.session_state.get('draft-dirty') else 'Your current plan · choose a meal to get started')
    start=date.fromisoformat(draft['start_date'])
    for day,column in enumerate(st.columns(5,gap='small')):
        with column:
            with st.container(border=True,key=f'day-card-{day}'):
                when=start+timedelta(days=day)
                st.html('<div class="day-heading">'+when.strftime('%A')+'</div><div class="day-date">'+when.strftime('%b %d')+'</div>')
                for slot in [s for s in draft['slots'] if s['day']==day]:
                    meal=slot['meal'];st.html('<div class="meal-label">'+meal+'</div>')
                    if not slot['dishes']:
                        st.html('<div class="empty-meal">'+('Skipped for now' if slot.get('skipped') else 'Something delicious goes here')+'</div>')
                    for dish in slot['dishes']:
                        recipe=byid.get(dish['recipe_id'])
                        if recipe:
                            photo(recipe,small=True)
                            st.html('<div class="plan-dish-title">'+escape(recipe['title'])+'</div><div class="quiet-note">'+str(dish['servings'])+(' person · ' if dish['servings']==1 else ' people · ')+str(recipe['minutes'])+' min · '+escape(dish['state'])+'</div>')
                            actions=st.columns(2)
                            if actions[0].button('Cook',key='plan-cook-'+dish['id'],disabled=dish['state']!='outstanding',width='stretch'):
                                persisted=next((p for p in saved if p['id']==draft['id']),None)
                                linked=next((d for s in persisted['slots'] for d in s['dishes'] if d['id']==dish['id'] and d['state']=='outstanding'),None) if persisted else None
                                go_cook(recipe,{'plan_id':persisted['id'],'dish_id':linked['id'],'dish_revision':linked['revision']} if linked else None,dish['servings']);st.rerun()
                            if actions[1].button('Remove',key='plan-remove-'+dish['id'],disabled=dish['state']=='completed',width='stretch'):
                                new=edit_draft();target=next(s for s in new['slots'] if s['day']==day and s['meal']==meal);target['dishes']=[d for d in target['dishes'] if d['id']!=dish['id']];st.rerun()
                            with st.popover('Edit meal',icon=':material/tune:'):
                                servings=st.number_input('People',1,10,value=dish['servings'],key='people-'+dish['id'])
                                time=st.number_input('Meal time budget',1,20000,value=slot.get('minutes') or (15 if meal=='breakfast' else 45),key='time-'+dish['id'])
                                resolution=st.selectbox('Meal status',['Keep dish','Skip dish','Takeout','Leftovers'],key='status-'+dish['id'])
                                if st.button('Apply changes',key='edit-'+dish['id']):
                                    new=edit_draft();target=next(s for s in new['slots'] if s['day']==day and s['meal']==meal);d=next(d for d in target['dishes'] if d['id']==dish['id']);d['servings']=int(servings);target['minutes']=int(time)
                                    if resolution!='Keep dish':d['state']='skipped' if resolution=='Skip dish' else 'annotation-resolved';d['annotation']=resolution
                                    st.rerun()
                        else:st.warning('Recipe needs review or replacement.')
                    if st.button('＋ Choose a dish',key=f'choose-{day}-{meal}',width='stretch'):
                        choose_for_slot(day,meal);st.rerun()
                    if not slot['dishes'] and not slot.get('skipped'):
                        if st.button('Skip',key=f'skip-{day}-{meal}',width='stretch'):
                            new=edit_draft();next(s for s in new['slots'] if s['day']==day and s['meal']==meal)['skipped']=True;st.rerun()
    missing=[s for s in draft['slots'] if not s['dishes'] and not s.get('skipped')]
    st.divider();left,right=st.columns([3,1])
    with left:
        st.caption(f'{len(missing)} meals still open' if missing else 'All meals are chosen or explicitly skipped.')
        if missing and st.button('Skip the remaining unplanned meals',key='skip-unplanned'):
            new=edit_draft()
            for s in new['slots']:
                if not s['dishes']:s['skipped']=True
            st.rerun()
    validation=call('POST','/plan-change-previews',draft)
    hard=[];soft=[];accepted=[]
    if validation:
        hard=[f for f in validation['findings'] if f['hard']];soft=[f for f in validation['findings'] if not f['hard']]
        other=[f for f in hard if not f['key'].startswith('empty:')]
        for f in other:st.error(f['message'])
        if soft:
            with st.expander(f'Review {len(soft)} time or variety exceptions',expanded=True):
                for f in soft:
                    if st.checkbox(f['message'],key='permit-'+draft['draft_id']+'-'+f['key']):accepted.append(f['key'])
    with right:
        if st.button('Save my plan',key='plan-save',type='primary',width='stretch',disabled=bool(hard) or len(accepted)!=len(soft) or validation is None):
            exact=copy.deepcopy(draft);exact['permissions']=list(set(exact['permissions']+accepted))
            result=call('POST','/plan-saves',{'draft':exact,'expected':exact['revision']-1,'confirmed':True})
            if result:
                new=changed(result);new['revision']+=1;st.session_state['draft']=new;st.session_state['draft-dirty']=False;st.toast('Plan saved. Pantry unchanged.');st.rerun()
    with st.expander('Shopping list for your selected dishes',expanded=bool(sum(len(s['dishes']) for s in draft['slots']))):
        shopping=call('POST','/shopping-previews',draft)
        if shopping:
            if shopping['lines']:
                readable=[{'Ingredient':line['ingredient'].capitalize(),'Needed':display_amount(line['needed'])+' '+line['unit'],'On hand':display_amount(line['available'])+' '+line['unit'],'To buy':display_amount(line['shortage'])+' '+line['unit'] if line['shortage'] is not None else 'Check units','Note':line['note']} for line in shopping['lines']]
                st.dataframe(readable,hide_index=True,width='stretch')
                st.caption('Quantities shown to two decimal places; ~ means rounded. Shopping and stock calculations retain full precision.')
            else:st.caption('Choose a dish to start your list.')
    if st.button('Start a new plan',key='plan-reset'):
        st.session_state['draft']=fresh_plan(start);st.session_state['draft-dirty']=False;st.rerun()


def inventory_page(recipes=None):
    st.header('Pantry')
    stock=call('GET','/inventory')
    if stock is None:return
    st.caption('Track ingredients and update quantities. Planning never deducts stock.')
    pending=st.session_state.get('stock-delete')
    if pending and pending['version']!=stock['version']:
        st.session_state.pop('stock-delete',None)
        st.warning('Pantry changed. Select Delete again to review the current ingredient.')
        pending=None
    if not stock['lines']:st.info('Your pantry is empty. Add an ingredient below.')
    else:
        heading=st.columns([3,2,1])
        heading[0].markdown('**Ingredient**');heading[1].markdown('**On hand**')
    for line in stock['lines']:
        with st.container(border=True):
            name_col,amount_col,action_col=st.columns([3,2,1])
            name_col.write(line['ingredient'].capitalize())
            amount_col.write(display_amount(line['amount'])+' '+line['unit'])
            if action_col.button('Delete',key='stock-delete-'+line['ingredient'],width='stretch'):
                st.session_state['stock-delete']={'line':dict(line),'version':stock['version']}
                st.rerun()
            if pending and pending['line']['ingredient']==line['ingredient']:
                st.write('Delete '+line['ingredient'].capitalize()+' from your pantry?')
                cancel_col,confirm_col=st.columns(2)
                if cancel_col.button('Cancel',key='stock-delete-cancel',width='stretch'):
                    st.session_state.pop('stock-delete',None);st.rerun()
                if confirm_col.button('Delete',key='stock-delete-confirm',type='primary',width='stretch'):
                    result=call('POST','/inventory/edits',{'line':pending['line'],'version':pending['version'],'remove':True,'add':False})
                    st.session_state.pop('stock-delete',None)
                    if result:
                        st.toast('Ingredient deleted.');st.rerun()
    names=sorted({x['ingredient'] for r in recipes or [] for x in r['ingredients']})
    chosen=st.selectbox('Ingredient',['Choose an ingredient']+names+['Other ingredient'],key='stock-choice')
    with st.form('inventory-edit-form'):
        name=st.text_input('New ingredient name',key='stock-name') if chosen=='Other ingredient' else (chosen if chosen!='Choose an ingredient' else '')
        unit=st.selectbox('Unit',['g','kg','ml','l','count'],key='stock-unit')
        amount=st.text_input('Amount',value='0',key='stock-amount')
        operation=st.selectbox('Change type',['Set amount','Add amount'],key='stock-operation')
        if st.form_submit_button('Save ingredient'):
            result=call('POST','/inventory/edits',{'line':{'ingredient':name,'amount':amount,'unit':unit},'version':stock['version'],'remove':False,'add':operation=='Add amount'})
            if result:st.toast('Inventory updated. Review a new cooking preview after stock changes.');st.rerun()

def cooking_page(recipes):
    st.header('Cook')
    st.write('Review actual ingredients; confirm before deducting stock.')
    if not recipes:st.info('No eligible recipes available.');return
    target=st.session_state.get('cook-target')
    default_index=next((i for i,r in enumerate(recipes) if r['id']==target),0)
    recipe=st.selectbox('Dish actually cooked',recipes,index=default_index,format_func=label_recipe,key='cook-recipe')
    photo(recipe,small=True)
    servings=int(st.number_input('Servings cooked',1,10,value=int(st.session_state.get('cook-target-servings',1)),step=1,key='cook-servings'))
    plans=call('GET','/plans') or [];link_options=[]
    for p in plans:
        for slot in p['slots']:
            for d in slot['dishes']:
                if d['state']=='outstanding' and (d['recipe_id'],d['recipe_revision'])==(recipe['id'],recipe['revision']):
                    link_options.append({'plan_id':p['id'],'dish_id':d['id'],'dish_revision':d['revision'],'label':f"{p['start_date']} day {slot['day']+1} {slot['meal']} · {d['servings']} diners"})
    target_link=st.session_state.get('cook-target-link')
    linked=st.multiselect('Optional: planned dishes this cooking completes',link_options,default=[l for l in link_options if target_link and l['dish_id']==target_link['dish_id'] and l['plan_id']==target_link['plan_id']],format_func=lambda x:x['label'],key='cook-links')
    selection={'recipe_id':recipe['id'],'recipe_revision':recipe['revision'],'servings':servings,'links':[{k:v for k,v in l.items() if k!='label'} for l in linked]}
    context=json.dumps(selection,sort_keys=True)
    if st.session_state.get('cook-context')!=context:
        st.session_state['cook-context']=context;st.session_state.pop('cook-preview',None);st.session_state.pop('cook-estimate',None)
        first=call('POST','/cooking-previews',selection)
        if first:st.session_state['cook-estimate']=first
    if st.button('Refresh ingredient estimate',key='cook-estimate-button'):
        p=call('POST','/cooking-previews',selection)
        if p:st.session_state['cook-estimate']=p;st.session_state.pop('cook-preview',None)
    estimate=st.session_state.get('cook-estimate')
    if estimate:
        st.caption('Check actual amounts before confirming. Counted ingredients use whole numbers; enter 0 if unused.')
        fractional=[x for x in estimate['actual'] if x['unit']=='count' and Decimal(str(x['amount']))!=Decimal(str(x['amount'])).to_integral_value()]
        use_whole=st.session_state.get('cook-whole-id')==estimate['preview_id']
        if fractional and not use_whole:
            for x in fractional:
                suggestion=actual_editor_lines([x],True)[0]['amount']
                st.info(x['ingredient'].capitalize()+': recipe estimate '+compact_amount(x['amount'])+' → suggested '+suggestion+' whole. Adjust to what you used.')
            if st.button('Use suggested whole amounts',key='cook-round-counts'):
                st.session_state['cook-whole-id']=estimate['preview_id'];st.session_state.pop('cook-preview',None);st.rerun()
        edited=st.data_editor(actual_editor_lines(estimate['actual'],use_whole),num_rows='fixed',disabled=['ingredient','unit'],key='cook-actual-'+estimate['preview_id']+('-whole' if use_whole else ''),width='stretch')
        if st.session_state.get('cook-preview') and st.session_state.get('cook-reviewed-edit')!=json.dumps(list(edited),sort_keys=True):st.session_state.pop('cook-preview',None)
        for n in estimate['notices']:
            if not n.get('whole_count_required'):st.caption(n['ingredient'].capitalize()+': suggested '+compact_amount(n['proposed'])+' after rounding. Check the amount used.')
        if st.button('Review exact actual amounts',key='cook-preview-button'):
            p=call('POST','/cooking-previews',dict(selection,actual=list(edited)))
            if p:st.session_state['cook-preview']=p;st.session_state['cook-request-id']=uuid4().hex;st.session_state['cook-reviewed-edit']=json.dumps(list(edited),sort_keys=True)
    p=st.session_state.get('cook-preview')
    if p:
        st.subheader('Confirm this deduction')
        st.caption('~ marks a rounded display value. Your reviewed actual amounts determine the deduction; stock calculations retain full precision.')
        st.dataframe([{'Ingredient':x['ingredient'].capitalize(),'On hand':display_amount(x['before'])+' '+x['unit'],'Used':display_amount(x['actual_use'])+' '+x['unit'],'After cooking':display_amount(x['after_if_sufficient'])+' '+x['unit'] if x['after_if_sufficient'] is not None else 'Insufficient stock'} for x in p['balance_preview']],hide_index=True,width='stretch')
        st.caption(f"Completes {len(p['links'])} explicitly linked dish(es); unlinked cooking leaves plan status unchanged.")
        for f in p['findings']:st.error(f['message'])
        if st.button('Confirm cooking and deduct once',key='cook-confirm',type='primary',disabled=bool(p['findings']) or bool(p['notices'])):
            result=call('POST','/cooking-confirmations',{'preview_id':p['preview_id'],'request_id':st.session_state['cook-request-id'],'action':'cook','confirmed':True})
            if result:
                st.toast('Cooking recorded once.');st.session_state.pop('cook-preview',None);st.session_state.pop('cook-estimate',None)
        if st.button('Cancel deduction preview',key='cook-cancel'):st.session_state.pop('cook-preview',None);st.rerun()


def history_page():
    st.header('History')
    st.caption('Review cooking records and undo eligible entries.')
    events=call('GET','/cooking-events') or []
    for event in events:
        with st.expander(event['kind'].capitalize()+' · '+event.get('recipe',{}).get('title',event.get('original',''))+' · '+event['recorded'][:19]):
            st.dataframe(display_lines(event['actual']),hide_index=True)
            if event['kind']=='cook' and st.button('Review undo',key='undo-review-'+event['id']):
                u=call('POST','/undo-previews',{'event_id':event['id']})
                if u:st.session_state['undo-preview']=u;st.session_state['undo-request-id']=uuid4().hex
    undo=st.session_state.get('undo-preview')
    if undo:
        st.warning('Undo restores this event’s quantities and reopens only its unchanged linked dishes. Later stock or linked-dish edits block the whole undo.')
        for finding in undo.get('findings',[]):st.error(finding)
        st.dataframe(display_lines(undo['event']['actual']),hide_index=True)
        if st.button('Confirm undo once',key='undo-confirm',disabled=bool(undo.get('findings'))):
            result=call('POST','/undo-confirmations',{'preview_id':undo['preview_id'],'request_id':st.session_state['undo-request-id'],'action':'undo','confirmed':True})
            if result:st.session_state.pop('undo-preview',None);st.toast('Compensation recorded; original history preserved.');st.rerun()
        if st.button('Cancel undo preview',key='undo-cancel'):st.session_state.pop('undo-preview',None);st.rerun()

def planning_activity_summary(trace):
    """Translate safe dispatcher results into user-facing steps, never raw code."""
    labels={'read_preferences':'Checked your preferences','read_inventory':'Checked your pantry','retrieve_recipes':'Found matching recipes','validate_plan':'Reviewed the meal plan'}
    rows=[]
    for index,item in enumerate(trace,1):
        tool=item.get('tool','');result=item.get('result',{})
        if not isinstance(result,dict):result={}
        if result.get('error'):
            detail='This step could not finish. '+str(result.get('message','Please review the proposal before continuing.'))
        elif tool=='read_preferences':
            detail='Used your diner count, ingredient exclusions and meal-time limits.'
        elif tool=='read_inventory':
            detail=f"Checked {len(result.get('lines',[]))} ingredients currently on hand."
        elif tool=='retrieve_recipes':
            count=result.get('count',0)
            detail=f"Found {count} eligible {'recipe' if count==1 else 'recipes'} in your library."
        elif tool=='validate_plan':
            findings=result.get('findings',[])
            detail='All plan checks passed.' if result.get('valid') else f"{len(findings)} {'item needs' if len(findings)==1 else 'items need'} review before saving."
            notes=[str(f['message']) for f in findings if isinstance(f,dict) and f.get('message')]
            if notes:detail+=' '+' '.join(notes)
        else:detail='Completed a planning check.'
        rows.append((str(index)+'. '+labels.get(tool,'Planning check'),detail))
    return rows


def main():
    st.set_page_config(page_title='Pantry & Plan',page_icon='🥗',layout='wide',initial_sidebar_state='expanded')
    apply_style()
    if st.session_state.pop('scroll-top',False):
        # Fixed first-party navigation behavior; no imported/model-generated script.
        st.html("<script>(()=>{const m=document.querySelector('[data-testid=stMain]');if(m)m.scrollTo({top:0,behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});})();</script>",unsafe_allow_javascript=True)
    view=st.session_state.setdefault('view','Discover')
    with st.sidebar:
        navigation=[('Discover','explore'),('My plan','calendar_month'),('Pantry','kitchen')]
        for destination,icon in navigation:
            if st.button(destination,icon=':material/'+icon+':',help=destination,key='rail-'+destination.lower().replace(' ','-'),type='primary' if view==destination else 'tertiary',width='stretch'):
                set_view(destination);st.rerun()
        st.html('<div class="rail-divider"></div>')
        for destination,icon in [('History','history'),('Manage recipes','library_books'),('Preferences','tune')]:
            if st.button(destination,icon=':material/'+icon+':',help=destination,key='rail-'+destination.lower().replace(' ','-'),type='primary' if view==destination else 'tertiary',width='stretch'):
                set_view(destination);st.rerun()
    flash=st.session_state.pop('flash',None)
    if flash:st.toast(flash,icon=':material/check:')
    if not call('GET','/health'):
        st.info('Start the local application using the README launch instructions.');return
    all_recipes=call('GET','/recipes?include_unreviewed=true') or []
    eligible=call('GET','/recipes') or []
    if view=='Discover':discover_page(eligible)
    elif view=='My plan':planner_page(all_recipes)
    elif view=='Pantry':inventory_page(all_recipes)
    elif view=='Cooking':
        if st.button('Back to recipes',key='cook-back',icon=':material/arrow_back:'):set_view('Discover');st.rerun()
        cooking_page(eligible)
    elif view=='History':history_page()
    elif view=='Manage recipes':manage_recipes_page(all_recipes)
    elif view=='Preferences':preferences_page(all_recipes)
    trace=st.session_state.get('trace')
    if trace:
        with st.expander('Planning activity',expanded=False):
            st.caption('Steps used to prepare your proposal. No changes are saved here.')
            summary=planning_activity_summary(trace)
            for title,detail in summary:
                st.markdown('**'+title+'**')
                st.text(detail)
            if st.checkbox('I reviewed this summary',key='trace-reviewed'):
                report='Planning activity\n\n'+'\n\n'.join(title+'\n'+detail for title,detail in summary)
                st.download_button('Export reviewed summary',report,file_name='reviewed-planning-summary.txt',mime='text/plain',key='trace-download')

if __name__=='__main__':main()
