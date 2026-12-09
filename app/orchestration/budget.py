import time
from app.contracts.errors import require

class Budget:
    def __init__(self,seconds=120,clock=time.monotonic):
        self.clock=clock;self.deadline=clock()+seconds;self.calls=0;self.revisions=0
    def remaining(self):
        value=self.deadline-self.clock()
        require(value>0,"PlanningBudgetExceeded","Planning deadline exhausted; explicitly retry if needed.")
        return value
    def next_call(self):
        require(self.calls<3,"PlanningBudgetExceeded","Three provider calls exhausted.")
        self.calls+=1
        return min(60,self.remaining())
    def revise(self):
        require(self.revisions<1,"PlanningBudgetExceeded","One requested revision exhausted.")
        self.revisions+=1
