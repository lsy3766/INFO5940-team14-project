from collections import OrderedDict

class ResultCache:
    def __init__(self,capacity=100):
        self.capacity=capacity
        self.entries=OrderedDict()
    def get(self,key):
        if key not in self.entries:return None
        self.entries.move_to_end(key)
        return self.entries[key]
    def put(self,key,value):
        self.entries[key]=tuple(value)
        self.entries.move_to_end(key)
        while len(self.entries)>self.capacity:self.entries.popitem(last=False)
    def clear(self):self.entries.clear()
