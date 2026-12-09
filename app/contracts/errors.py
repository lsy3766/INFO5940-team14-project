class DomainError(Exception):
    def __init__(self, code: str, message: str, trace=None):
        self.code, self.message = code, message
        self.trace = trace or []
        super().__init__(message)

def require(condition: bool, code: str, message: str):
    if not condition:
        raise DomainError(code, message)
