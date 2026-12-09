import asyncio
import pytest
from app.contracts.errors import DomainError
from app.adapters.provider import GeminiProvider

def test_missing_key_fails_without_calls():
    with pytest.raises(DomainError) as e:asyncio.run(GeminiProvider('').turn([],[],0.01))
    assert e.value.code=='ModelUnavailable'
