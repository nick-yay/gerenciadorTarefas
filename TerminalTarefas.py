import Gerenciador

print("======================")
print("Gerenciador de Tarefas")
print("======================\n")


while True:
    print(
        " 1 - Criar\n",
        "2 - Listar\n",
        "3 - Buscar\n",
        "4 - Editar\n",
        "5 - Remover\n"
    )
    
    opcao=input()
    
    if opcao=="1":
        Gerenciador.criarTarefa()
        
    elif opcao=="2":
        Gerenciador.listarTarefas()
        
    elif opcao=="3":
        print(Gerenciador.buscarTarefa(int(input("id: "))))
        print("\n")
        
    elif opcao=="4":
        Gerenciador.editarTarefa()
        print("\n")
        
    elif opcao=="5":
        Gerenciador.delTarefa(int(input("id: ")))
        print("\n")
        