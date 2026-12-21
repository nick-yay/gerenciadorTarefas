from Tarefa import Tarefa
from datetime import date
from Status import Status 
from fastapi import FastAPI, HTTPException
from TarefaReponse import TarefaResponse
from TarefaRequest import TarefaRequest

tarefas: list[Tarefa] = []
app=FastAPI()

@app.get("/")
def inicio():
    return {"mensagem": "API funcionando"}

@app.get("/tarefas", response_model=list[TarefaResponse])
def getTarefas():
    return tarefas

@app.get("/tarefas/{id}", response_model=TarefaResponse, status_code=200)
def getTarefas(id: int):
    for t in tarefas:
        if t.id==id:
            return t
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

@app.post("/tarefas", response_model=TarefaResponse, status_code=201)
def postTarefa(data: TarefaRequest):
    tarefa=Tarefa(
        nome=data.nome,
        descricao=data.descricao,
        dataPrazo=data.dataPrazo,
        status=data.status
    )
    
    tarefas.append(tarefa)
    return tarefa

@app.put("/tarefas/{id}", response_model=TarefaResponse, status_code=200)
def putTarefa(data: TarefaRequest):
    for t in tarefas:
        if t.id==id:
            t.nome=data.nome
            t.descricao=data.descricao
            t.dataPrazo=data.dataPrazo
            t.status=data.status
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")