from app.contracts.errors import require
from app.contracts.recipes import Recipe
from app.policies.eligibility import eligible,allowed
from app.policies.identity import normalize
from .cache import ResultCache

class RecipeService:
    def __init__(self,gateway,fetcher=None):self.gateway,self.fetcher,self.cache=gateway,fetcher,ResultCache()
    def all_records(self):return self.gateway.recipes()
    def get(self,id,revision=None):return self.gateway.recipe(id,revision)
    def search(self,query="",meal=None,cuisine=None):
        profile=self.gateway.profile();catalog=self.gateway.catalog_version()
        key=(normalize(query) if query.strip() else "",meal,cuisine,catalog,profile.revision,tuple(sorted(profile.exclusions)))
        cached=self.cache.get(key)
        if cached is not None:
            records=[self.get(id,revision) for id,revision in cached]
            return [r for r in records if allowed(r,profile.exclusions)]
        terms=key[0].split()
        records=[r for r in self.gateway.recipes() if allowed(r,profile.exclusions) and (meal is None or meal in r.meals) and (cuisine is None or r.cuisine==cuisine)]
        def score(r):
            text=normalize(r.title+" "+" ".join(x.ingredient for x in r.ingredients))
            return sum(t in text for t in terms)
        records=[r for r in records if not terms or score(r)>0]
        records.sort(key=lambda r:(-score(r),r.id))
        if self.gateway.catalog_version()==catalog and self.gateway.profile().revision==profile.revision:self.cache.put(key,[(r.id,r.revision) for r in records])
        return records
    def coverage(self):
        records=[r for r in self.gateway.recipes() if eligible(r)]
        return {'eligible_distinct':len({r.id for r in records}), 'floor_met':len({r.id for r in records})>=45,
                'cuisines':sorted({r.cuisine for r in records}),'meals':sorted({m for r in records for m in r.meals})}
    def save(self,recipe,expected):
        require(recipe.revision==expected+1,'RevisionConflict','Recipe revision must follow the expected revision.')
        recipe=recipe.model_copy(deep=True)
        if recipe.provenance.reviewed and not recipe.archived:
            require(eligible(recipe),'IneligibleRecipe','Complete ingredient amounts, instructions, source permission and main-dish family before marking reviewed.')
        # Ineligible records may be retained for review, but are never retrieved automatically.
        if recipe.base_revision:
            require(recipe.provenance.reviewed,'VariantApprovalRequired','Explicitly review the entire variant before saving.')
            try:
                base_id,revision=recipe.base_revision.rsplit(':',1)
                base=self.get(base_id,int(revision))
            except (ValueError,TypeError):
                require(False,'InvalidInput','Variant base must identify a real recipe ID and revision.')
            require(eligible(base),'IneligibleRecipe','Variant base must remain eligible for reviewed use.')
            require(recipe.family==base.family and recipe.role==base.role,'InvalidInput','Variants retain their reviewed base role and dish-family identity.')
            require(allowed(recipe,self.gateway.profile().exclusions),'ExclusionViolation','Review a compatible variant; hard exclusions cannot be relaxed.')
        result=self.gateway.save_recipe(recipe,expected);self.cache.clear();return result
    def archive(self,id,expected):
        r=self.get(id);require(r.revision==expected,'RevisionConflict','Recipe changed.')
        r.archived=True;r.revision=expected+1;return self.save(r,expected)
    async def preview_import(self,url):
        require(self.fetcher is not None,'ImportBlocked','URL fetch unavailable; paste attributed source text.')
        from app.adapters.recipe_parser import parse_recipe
        text=await self.fetcher.fetch(url)
        return parse_recipe(text,url)
    def preview_text(self,text,source):
        from app.adapters.recipe_parser import parse_recipe
        return parse_recipe(text,source)
