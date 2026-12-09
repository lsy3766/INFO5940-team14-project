from decimal import Decimal
import pytest
from hypothesis import given, strategies as st
from app.contracts.inventory import Preferences
from app.contracts.recipes import IngredientLine
from app.contracts.errors import DomainError
from app.policies.identity import normalize
from app.policies.quantities import canonical, totals
from tests.strategies.domain import quantities

@given(quantities())
def test_exact_contract_roundtrip(q):
    assert IngredientLine.model_validate_json(q.model_dump_json())==q
    assert canonical(canonical(q))==canonical(q)
    assert normalize(normalize(q.ingredient))==normalize(q.ingredient)

@given(quantities())
def test_compatible_conversion_and_sum(q):
    if q.unit=="g":
        kg=q.model_copy(update={"amount":q.amount/1000,"unit":"kg"})
        assert canonical(kg)==canonical(q)
    assert totals([q,q])[(normalize(q.ingredient),q.unit)]==q.amount*2

@pytest.mark.parametrize("diners",[0,11,1.5,True])
def test_invalid_diners(diners):
    with pytest.raises(ValueError):Preferences(diners=diners)

def test_fractional_count_requires_review():
    with pytest.raises(DomainError):canonical(IngredientLine(ingredient="egg",amount="0.5",unit="count"),actual=True)

from tests.strategies.domain import documents
@given(documents())
def test_all_domain_document_roundtrips(document):
    assert type(document).model_validate_json(document.model_dump_json())==document


@given(st.decimals(min_value='0',max_value='100',places=5,allow_nan=False,allow_infinity=False))
def test_explicit_whole_count_draft_suggestions_preserve_source_and_integer_boundary(amount):
    from app.ui import actual_editor_lines
    source=[{'ingredient':'fictional counted ingredient','amount':str(amount),'unit':'count'}]
    suggested=actual_editor_lines(source,whole_counts=True)
    value=Decimal(suggested[0]['amount'])
    assert value==value.to_integral_value()
    assert value>=1 if amount>0 else value==0
    assert source[0]['amount']==str(amount)
