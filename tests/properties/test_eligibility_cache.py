from hypothesis import given,strategies as st
from app.recipes.cache import ResultCache

@given(st.lists(st.integers(min_value=0,max_value=500),max_size=250))
def test_bounded_cache_matches_reference(keys):
    cache=ResultCache()
    for key in keys:
        cache.put(key,[key])
        assert len(cache.entries)<=100
        assert cache.get(key)==(key,)
    assert cache.get(('other-revision',)) is None

def test_archive_invalidates_results(services):
    g,r,i,c=services
    assert len(r.search())==1
    r.archive('rice',1)
    assert r.search()==[] and r.get('rice',1).archived
