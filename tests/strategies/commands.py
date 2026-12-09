"""Shared realistic command parameters for the one-ingredient reference model."""
from hypothesis import strategies as st
stock_corrections=st.integers(min_value=0,max_value=1000)
