import random
import datetime

def menu():
    nome_arq = 'log.txt'
    while True:
        print('Monitor LogPy')
        print('1 - Gerar logs')
        print('2 - Analisar logs')
        print('3 - Gerar e Analisar logs')
        print('4 - Sair')
        opcao = input('Excolha um opção: ')
        if opcao == '1':
           try:
               qtd = int(input('Quantidade de logs'))
               gerarArquivo(nome_arq, qtd)
           except:
              print('qtd incorreta')
        elif opcao == '2':
            analisarlog(nome_arq)
        elif opcao == '3':
            try:
                qtd = int(input('Quantidade de logs'))
                gerarArquivo(nome_arq, qtd)
            except:
                print('qtd incorreta')
        elif opcao == '4':
            print('Ate mais')
            break
        else:
            print('opção errada')
            
            
def gerarArquivo(nome_arq, qtd):
    with open(nome_arq, 'w', encoding='UTF-8') as arq:
        for i in range(qtd):
            arq.write(montarlog(i) + '/n')
        print('logs geradas')
        
def montarlog(i):
    data = gerarDataHora(i)
    ip = geraip(i)
    recurso = gerarRecursp(i)
    metodo = gerarStatus(i)
    status = gerarStatus(i)
    tempo = gerarTempo(i)
    agente = gerarAgente(i)
    return f'[{data}] {ip} - {metodo} - {status} - {recurso} - {tempo}ms - 500mb - HTTP/1.1 - {agente} - /home'

def gerarDataHora(i):
    base = datetime.datetime(2026, 3, 30, 22, 8, 0)
    data = datetime.timedelta(seconds=i * random.randint(5,20))
    return (base + data.strftime('%d/%m/%Y %HH:%M:%S'))

def geraip(i)
    r = random.randint(1,6)
    
    if i >= 20 and i <= 30:
        return '200.0.111.345'
    
    elif r ==1:
        return '192.168.5.8'
    elif r == 2:
        return '192.168.5.6'
    elif r == 3:
        return '192.168.5.9'
    elif r == 4:
        return '192.168.5.8'
    elif r == 5:
        return '192.168.5.8'
    else:
        return '192.168.65.8'
                  
        
        