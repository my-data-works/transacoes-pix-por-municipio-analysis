class MessageEmpty(Exception):
    def __init__(self, message: str, erros: list):
        super().__init__(message)
        self.message = message
        self.erros = erros
