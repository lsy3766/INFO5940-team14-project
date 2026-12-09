import time

class Trace:
    """Request/session-only evidence; no file or database sink."""
    def __init__(self):self.items=[]
    def add(self,name,arguments,result):
        # Only dispatcher-generated safe summaries, never SDK/raw prompt/header objects.
        self.items.append({'tool':name,'arguments':arguments,'result':result,'monotonic':time.monotonic()})
    def result(self):return list(self.items)
