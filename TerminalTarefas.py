import main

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
        main.criarTarefa()
        
    elif opcao=="2":
        main.listarTarefas()
        
    elif opcao=="3":
        print(main.buscarTarefa(int(input("id: "))))
        print("\n")
        
    elif opcao=="4":
        main.editarTarefa()
        print("\n")
        
    elif opcao=="5":
        main.delTarefa(int(input("id: ")))
        print("\n")
        