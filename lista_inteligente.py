from lista_produtos import dados

lista = {}

def criar_lista(produto):
    encontrado = False
    for categoria, itens in dados.items():
        if produto in itens:
            encontrado = True
      
            if categoria not in lista:
                lista[categoria] = []
       
            if produto not in lista[categoria]:
                lista[categoria].append(produto)
                print(f"Produto '{produto}' adicionado em {categoria}")
            else:
                print(f"Produto '{produto}' já está em {categoria}")
            break

    if not encontrado:
        print("Produto não encontrado em nenhuma categoria!")
        
def salvar_lista():
    if len(lista) == 0:
        print("Não há nenhum produto para salvar na lista!")
    
    else:
        with open("lista_compras.txt", "w", encoding="utf-8") as file:
            file.write(f"{"-"*10}LISTA DE PRODUTOS{"-"*10}\n")
            for categoria,itens in lista.items():
                file.write(f"\n{categoria}:\n")
                for item in itens:
                    file.write(f"   -{item}\n")
            
            print("lista salva com sucesso!!!")
   
    