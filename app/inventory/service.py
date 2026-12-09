class InventoryService:
    def __init__(self,gateway):self.gateway=gateway
    def read(self):return self.gateway.stock()
    def edit(self,line,version,remove=False,add=False):return self.gateway.edit_stock(line,version,remove,add)
