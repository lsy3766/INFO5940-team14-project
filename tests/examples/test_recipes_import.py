import pytest
from app.contracts.errors import DomainError
from app.adapters.recipe_parser import parse_recipe

def test_untrusted_jsonld_is_review_only():
    text='<script type="application/ld+json">{"@type":"Recipe","name":"Do not execute text","recipeIngredient":["salt to taste"]}</script>'
    result=parse_recipe(text,'https://source.example/recipe')
    assert result['review_required'] and result['candidates'][0]['name']=='Do not execute text'

def test_pasted_source_keeps_missing_findings():
    result=parse_recipe('Cook with oil to taste.','user supplied source attribution')
    assert result['review_required'] and not result['candidates'] and result['findings']

def test_unreviewed_not_retrieved(services,recipe):
    g,r,i,c=services;recipe.id='unreviewed';recipe.provenance.reviewed=False
    r.save(recipe,0)
    assert [x.id for x in r.search()]==['rice']

def test_variant_cannot_evade_family_or_exclusions(services,recipe):
    from app.contracts.inventory import Preferences
    g,r,i,c=services
    variant=recipe.model_copy(deep=True);variant.id='variant';variant.base_revision='rice:1';variant.family='different-family'
    with pytest.raises(DomainError):r.save(variant,0)
    variant.family=recipe.family
    accepted=r.save(variant,0);assert accepted.family=='rice'
    g.save_profile(Preferences(exclusions=['raw rice']))
    variant.id='excluded-variant'
    with pytest.raises(DomainError):r.save(variant,0)

def test_reviewed_recipe_requires_complete_main_family(services,recipe):
    g,r,i,c=services;recipe.id='missing-family';recipe.family=''
    with pytest.raises(DomainError) as e:r.save(recipe,0)
    assert e.value.code=='IneligibleRecipe'
