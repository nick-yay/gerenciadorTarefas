from pydantic import BaseModel, ConfigDict
from datetime import date
from Status import Status
class TarefaRequest(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    
    nome: str
    descricao: str
    dataPrazo: date | None=None
    status: Status
    