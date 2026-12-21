from datetime import date
from Status import Status

class Tarefa:
    nextId: int=0
    def __init__(self, nome: str, descricao: str, dataPrazo: date | None = None, status: Status = Status.Backlog):
        self._id: int = Tarefa.nextId
        Tarefa.nextId+=1
        self.nome: str = nome
        self.descricao: str = descricao
        self._dataCriacao: date = date.today()
        self.dataPrazo: date | None = dataPrazo
        self.status: Status = status
        
    def __str__(self) -> str:
        return f"id: {self.id}, nome: {self.nome}, descrição: {self.descricao}, dataCriacao: {self.dataCriacao}, prazo: {self.dataPrazo}, status: {self.status.value}"
        
    @property
    def id(self) -> int:
        return self._id

    @property
    def nome (self) -> str:
        return self._nome
    
    @nome.setter
    def nome (self, nome: str):
        if nome=="":
            raise ValueError("O nome não pode ficar vazio")

        self._nome: str=nome
    
    @property
    def descricao (self) -> str:
        return self._descricao
            
    @descricao.setter
    def descricao (self, descricao: str):
        if descricao=="":
            raise ValueError("A descrição não pode ficar vazia")
        
        self._descricao: str=descricao
        
    @property
    def dataCriacao (self) -> date:
        return self._dataCriacao
    
    @property
    def dataPrazo (self) -> date | None:
        return self._dataPrazo
    
    @dataPrazo.setter
    def dataPrazo (self, dataPrazo: date | None):
        self._dataPrazo: date | None = dataPrazo
        
    @property
    def status (self) -> Status:
        return self._status
    
    @status.setter
    def status (self, status: Status):
        if status is None:
            raise ValueError("O status não pode ser nulo")

        self._status: Status=status
    
    
        
        

