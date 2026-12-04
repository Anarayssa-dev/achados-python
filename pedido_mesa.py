a = ['a', 'd', 'w', 'r', 'c.']
m = int()
c = int(1 < 100)
comando = [1, 2, 3, 4, -1]

# Aqui é aonde o programa deve começar 
def Configuração(a, m, c):
    print("--CONFIGURAÇÃO")
    a, m, c= input("area").split()
    #m = input("mesas em função da area")
    #c = input("cadeiras em cada mesas")
   
   
   #deu certos, porem colocar em outra def if 'salão':
        #print('vvvv')
        
        
        
#Essa é a segunda parte do programa
def ATENDIMENTOS(comando):
    print("--ATENDIMENTO")
    comando = int(input())
    while comando != -1:  
        if comando == 1 :
            # X é quantidades de pessoas e Y é canto do grupo
            pessoas_X = int(input('Quero uma mesa para '))
            area_Y = input('pessoas na area')        #print(f'Quero uma mesa para {input()} pessoas na area {Y}')
        #arrumar a frase acima
            texto = print("oiiiii")
            
        if comando == 2:
            print(sorted(a))
            #ordem alfabetica e o numero de mesas ocupadas
            break



Configuração(a, m, c)
ATENDIMENTOS(comando) 
#print(f'{Configuração(a, m, c)}')

