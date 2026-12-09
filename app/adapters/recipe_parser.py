import json
from bs4 import BeautifulSoup
from app.contracts.errors import require

def parse_recipe(text,source):
    require(len(text.encode('utf-8'))<=2*1024*1024,'InvalidInput','Source text exceeds 2 MiB.')
    soup=BeautifulSoup(text,'html.parser')
    found=[]
    def visit(obj,depth=0):
        if depth>12:return
        if isinstance(obj,list):
            for x in obj[:500]:visit(x,depth+1)
        elif isinstance(obj,dict):
            types=obj.get('@type',[])
            if types=='Recipe' or isinstance(types,list) and 'Recipe' in types:found.append(obj)
            if '@graph' in obj:visit(obj['@graph'],depth+1)
    for script in soup.find_all('script',type='application/ld+json')[:20]:
        try:visit(json.loads(script.string or script.get_text()))
        except (ValueError,RecursionError):continue
    if not found:
        try:visit(json.loads(text))
        except (ValueError,RecursionError):pass
    # Raw fields are evidence for a review form, never automatically trusted typed recipes.
    return {'source':source,'candidates':found,'pasted_text':soup.get_text(' ',strip=True)[:100000] if not found else '',
            'review_required':True,'findings':['Review quantities, units, servings, time, instructions, role/family, meal/cuisine tags, provenance and permission before automatic use.']}
