from pydantic import BaseModel, ConfigDict
from datetime import date
from Status import Status

class TarefaResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    
    id: int
    nome: str
    descricao: str
    dataCriacao: date
    dataPrazo: date | None=None
    status: Status
    