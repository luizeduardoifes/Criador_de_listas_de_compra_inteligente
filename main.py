import os
import time
from lista_inteligente import criar_lista, salvar_lista

def main():
    while True:
        os.system("cls")
        print("lista de compras inteligente")
        print("1-Digitar o Produto na seleção de lista.\n2-Salvar a lista.\n3-Sair.")
        opcao = input("Digita a Opção: ")
        os.system("cls")
        try:
            valor = int(opcao)
            match valor:
                case 1:
                    produto = input("Digite o produto que queira comprar: ").lower()
                    criar_lista(produto)
                    print("Aperte o enter para continuar",end="")
                    input()
                    print("voltando ao menu...")
                    time.sleep(3)
                
                case 2:
                    salvar_lista()
                    print("Aperte o enter para continuar",end="")
                    input()
                    print("voltando ao menu...")
                    time.sleep(3)
                    
                case 3:
                    break
        
        except ValueError:
            print("Erro! a opção tem que ser numero inteira ou entre '1' ou '2'")
            print("Aperte o enter para continuar.",end="")
            input()
            print("Voltando ao sistema...")
            time.sleep(3)
        
        except KeyboardInterrupt:
            print("saindo do sistema...")
            
        
        
if __name__ == "__main__":
    main()