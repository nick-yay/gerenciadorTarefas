from enum import Enum, auto

class Status(Enum):
    Backlog = "backlog"
    A_Fazer = "a fazer"
    Em_Andamento = "em andamento"
    Bloqueada = "bloqueada"
    Revisao = "revisão"
    Concluida = "concluida"
    Cancelada = "cancelada"
    
    @staticmethod
    def opcoes_dic(opcao: str):
        opcoes = {
            "1": Status.Backlog,
            "2": Status.A_Fazer,
            "3": Status.Em_Andamento,
            "4": Status.Bloqueada,
            "5": Status.Revisao,
            "6": Status.Concluida,
            "7": Status.Cancelada
        }
        return opcoes.get(opcao)


        