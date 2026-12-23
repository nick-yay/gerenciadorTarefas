# Gerenciador de Tarefas

API REST em FastAPI para cadastrar e consultar tarefas. Os dados ficam apenas em memória e são perdidos ao reiniciar o servidor.

## Requisitos

- Python 3.15 ou superior (`requires-python` do `pyproject.toml`)
- [uv](https://docs.astral.sh/uv/)

## Execução

```powershell
uv sync
uv run fastapi dev main.py
```

A API sobe em `http://127.0.0.1:8000`; a documentação interativa fica em `/docs`.

## Endpoints

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/` | Verifica se a API está funcionando. |
| GET | `/tarefas` | Lista as tarefas. |
| GET | `/tarefas/{id}` | Retorna uma tarefa ou 404. |
| POST | `/tarefas` | Cria uma tarefa (201). |
| PUT | `/tarefas/{id}` | Atualiza uma tarefa ou retorna 404. |

Corpo de `POST` e `PUT`:

```json
{
  "nome": "Escrever README",
  "descricao": "Documentar a API",
  "dataPrazo": "2026-12-31",
  "status": "backlog"
}
```

`dataPrazo` é opcional. Valores de `status`: `backlog`, `a fazer`, `em andamento`, `bloqueada`, `revisão`, `concluida` e `cancelada`.

## Estrutura

- `main.py`: rotas da API.
- `Tarefa.py`: modelo de domínio com validações (nome e descrição não vazios).
- `TarefaRequest.py` e `TarefaReponse.py`: modelos de entrada e saída.
- `Status.py`: enum de status.
