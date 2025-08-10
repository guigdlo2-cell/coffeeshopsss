from colorama import Fore, Style, init
init(autoreset=True)
import json
from time import sleep
produtos = []
#funçao para salvar os dados em json
def salvar_dados():
    dados = {
        'produtos': produtos,
        'clientes': clientes,
        'pedidos': pedidos
    }
    with open('dados.json', 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
#funçao para carregar os dados salvos em json
def carregar_dados():
    global produtos, clientes, pedidos
    try:
        with open('dados.json', 'r', encoding='utf-8') as f:
            dados = json.load(f)
            produtos = dados.get('produtos', [])
            clientes = dados.get('clientes', [])
            pedidos = dados.get('pedidos', [])
    except FileNotFoundError:
        produtos = []
        clientes = []
        pedidos = []

#funçao para cadastrar produtos no sistema
def cadastrar_produto():
    nome_produto = input('Informe o nome do produto: ')
    preco = float(input('Informe o preço: R$'))
    ingredientes = input('Ingredientes do produto: ').split(',')
    produto = {
        'nome': nome_produto,
        'preco': preco,
        'ingredientes': [i.strip() for i in ingredientes]}
    produtos.append(produto)
    print(Fore.GREEN + f'O Produto {nome_produto} foi cadastrado com sucesso!')
#funçao para mostrar o cardapio
def mostrar_cardapio():
    print('CARREGANDO CARDÁPIO...')
    sleep(2)
    print(Fore.CYAN + '+=+=+==+ BEM VINDO AO CARDÁPIO +=+=+=+')
    for i, p in enumerate(produtos, 1):
        print(f'{i}. {p['nome']} - R$ {p['preco']:.2f}')
        print(Fore.BLACK + f'   Ingredientes: {', '.join(p['ingredientes'])}')
    print()
#funçao para remover produtos cadastrados
def remover_produto():
    if not produtos:
        print(Fore.RED + 'Nenhum produto cadastrado para remover.')
        sleep(2)
        return
    print(Fore.CYAN + '===== PRODUTOS CADASTRADOS =====')
    for i, p in enumerate(produtos, 1):
        print(f'{i}. {p['nome']} - R$ {p['preco']:.2f}')
    escolha = int(input(Fore.CYAN + 'Digite o número do produto a ser removido: ')) - 1
    if 0 <= escolha < len(produtos):
        removido = produtos.pop(escolha)
        print(Fore.GREEN + f'O produto {removido['nome']} foi removido!')
        sleep(2)
    else:
        print(Fore.RED + 'Digite um número válido.')
        sleep(2)

clientes = []
#funçao para cadastrar clientes no sistema
def cadastrar_cliente():
    nome = input('Nome do cliente: ')
    telefone = input('Telefone: ')
    email = input('Email: ')
    cliente = {
        'nome': nome,
        'telefone': telefone,
        'email': email 
        }
    
    clientes.append(cliente)
    print(Fore.GREEN + f'Cliente {nome} cadastrado com sucesso!')
    sleep(2)
#funçao para remover cliente cadastrados
def remover_cliente():
    if not clientes:
        print(Fore.RED + 'Nenhum cliente cadastrado para remover.')
        sleep(2)
        return
    print(Fore.CYAN + '-=-=-=-=-=-CLIENTES CADASTRADOS-=-=-=-=-=-')
    for i, c in enumerate(clientes, 1):
        print(f'{i}. {c['nome']} | Telefone: {c['telefone']} | Email: {c['email']}')
    escolha = int(input('Digite o número do cliente que deseja remover: ')) - 1
    if 0 <= escolha < len(clientes):
        removido = clientes.pop(escolha)
        print(Fore.GREEN + f'O Cliente {removido['nome']} foi removido!')
        sleep(2)
    else:
        print(Fore.RED + 'Digite um número válido.')
        sleep(2)

pedidos = []
#funçao para registrar pedidos
def registrar_pedido():
    if not clientes:
        print(Fore.RED + 'nenhum cliente encontrado. Cadastre um cliente antes.')
        return
    if not produtos:
        print(Fore.RED + 'Nenhum produto encontrado. Cadastre um produtos antes.')
        return

    print('Selecione o cliente:')
    for i, c in enumerate(clientes, 1):
        print(f'{i}. {c['nome']}')
    escolha_cliente = int(input('Número do cliente: ')) - 1
    cliente = clientes[escolha_cliente]

    print(Fore.CYAN + '+=+=+==+ BEM VINDO AO CARDÁPIO +=+=+=+')
    for i, p in enumerate(produtos, 1):
        print(f'{i}. {p['nome']} - R$ {p['preco']:.2f}')
        print(f'   Ingredientes: {', '.join(p['ingredientes'])}')
    print(Fore.RED + 'Digite 0 para finalizar o pedido.')

    itens_pedido = []
    while True:
        escolha_produto = int(input('Número do produto: '))
        if escolha_produto == 0:
            break
        quantidade = int(input('Quantidade: '))
        produto = produtos[escolha_produto - 1]
        itens_pedido.append({
            'produto': produto,
            'quantidade': quantidade
        })
        print(Fore.GREEN + f'{quantidade}x {produto['nome']} adicionado ao pedido.')

    if itens_pedido:
        pedido = {
            'cliente': cliente,
            'itens': itens_pedido
        }
        pedidos.append(pedido)
        print(Fore.GREEN + f'Pedido para {cliente['nome']} registrado com sucesso!')
        print('Resumo do pedido:')
        total = 0
        for item in itens_pedido:
            subtotal = item['produto']['preco'] * item['quantidade']
            total += subtotal
            print(f'- {item['quantidade']}x {item['produto']['nome']} = R$ {subtotal:.2f}')
        print(f'TOTAL: R$ {total:.2f}\n')
    else:
        print(Fore.RED + 'Nenhum item selecionado. Pedido cancelado.')
#funçao para mostrar os clientes cadastrados
def mostrar_clientes():
    sleep(2)
    if not clientes:
        print(Fore.RED + 'Nenhum cliente cadastrado. Digite 3 para cadastrar.')
        return
    print(Fore.CYAN + '-=-=-=-=-=-CLIENTES CADASTRADOS-=-=-=-=-=-')
    for i, c in enumerate(clientes, 1):
        print(f'{i}. Nome: {c['nome']} / Telefone: {c['telefone']} / Email: {c['email']}')
    print()

#menu interativo de facil utilizaçao
def menu():
    while True:
        print(Fore.CYAN + '#=====# COFFEE SHOPS TIA ROSA #=====#')
        print(Fore.YELLOW + '1. Cadastrar Produto')
        print(Fore.YELLOW + '2. Cadastrar Cliente')
        print(Fore.YELLOW + '3. Mostrar Cardápio')
        print(Fore.YELLOW + '4. Registrar Pedido')
        print(Fore.YELLOW + '5. Mostrar Clientes')
        print(Fore.YELLOW + '6. Remover Cliente')
        print(Fore.YELLOW + '7. remover Produto')
        print(Fore.RED + '8. Sair')
        opcao = input('Digite o número que corresponde a sua escolha: ')
        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            cadastrar_cliente()
        elif opcao == '3':
            mostrar_cardapio()
        elif opcao == '4':
            registrar_pedido()
        elif opcao == '5':
            mostrar_clientes()  
        elif opcao == '6':
            remover_cliente()  
        elif opcao == '7':
            remover_produto()
        elif opcao == '8':
            salvar_dados()
            print(Fore.BLACK + 'Saindo do sistema...')
            break
        else:
            print(Fore.RED + 'Opção inválida, tente novamente.')

if __name__ == '__main__':
    carregar_dados()
    menu()