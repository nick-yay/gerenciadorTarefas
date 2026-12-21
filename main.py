from Tarefa import Tarefa
from datetime import date
from Status import Status 
from fastapi import FastAPI
from TarefaReponse import TarefaResponse

tarefas: list[Tarefa] = []
app=FastAPI()

@app.get("/")
def inicio():
    return {"mensagem": "API funcionando"}

@app.get("/tarefas", response_model=list[TarefaResponse])
def getTarefas():
    return tarefas

'''



@app.post("/tarefas")
def criarTarefa():
    print("\n")
    nome=input("nome da tarefa: ")
    descricao=input("descrição: ")
    data=input("prazo (yyyy-mm-dd): ")
    dataPrazo=None
    if not data is None and not data=='':
        dataPrazo=date.fromisoformat(data)
    print(
            "1 - Backlog,",
            "2 - A Fazer,",
            "3 - Em Andamento,",
            "4 - Bloqueada,",
            "5 - Revisão,",
            "6 - Concluida,",
            "7 - Cancelada"
            )
    opcaoStatus=input()
    status=Status.opcoes_dic(opcaoStatus)
    
    tarefas.append(
        Tarefa(
            nome,
            descricao,
            dataPrazo,
            status
        )
    )

@app.get("/tarefas")
def listarTarefas():
    print("\n")
    for t in tarefas:
        print(t, "\n")

@app.get("/tarefas/{id}")
def buscarTarefa(id: int) -> Tarefa | None :
    for t in tarefas:
        if t.id==id:
            return t
    return None

@app.put("/tarefas")
def editarTarefa():
    print("\n")
    id = int(input("id: "))
    
    tarefa = buscarTarefa(id)
    
    if tarefa is None:
        print("Tarefa não encontrada")
        return
    
    nome=input("\nnovo nome: ")
    descricao=input("nova descricao: ")
    prazo=input("novo prazo (yyyy-mm-dd): ")
    
    if not nome == '' and not nome is None:
        tarefa.nome = nome
        
    if not descricao == '' and not descricao is None:
        tarefa.descricao = descricao
        
    if not prazo == '' and not prazo is None:
        tarefa.dataPrazo = date.fromisoformat(prazo)

@app.delete("/tarefas/{id}")
def delTarefa(id: int):
    tarefa=buscarTarefa(id)
    
    if tarefa is None:
        print("Tarefa não encontrada")
        return
    
    tarefas.remove(tarefa)
'''