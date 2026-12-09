from app.contracts.errors import require
from .quantities import canonical, totals

def sufficient(actual, stock):
    amounts=totals([canonical(x,actual=True) for x in actual])
    balances=totals(stock.lines)
    for key,value in amounts.items():
        require(value==0 or key in balances and balances[key]>=value, "InsufficientStock", f"{key[0]}: need {value} {key[1]}, available {balances.get(key,0)} {key[1]}, shortage {value-balances.get(key,0)} {key[1]}. Correct or restock, then review a fresh preview.")
    return amounts,balances
