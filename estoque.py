estoque = {
    "camisa": 150,
    "calça": 15,
    "bone": 25,
    "tenis de naique": 35
    }
#Mostrar estoque atual
print ("Estoque Atual : ")
for produto, quantidade in estoque.items():
    print (f"{produto} : {quantidade}") 
#Pedido Dados para o usuario do sistema
    nome_produto =input("\nInforme o nome do produt vendido : ")
    quantidade_vendida = int(input("\nInforme a quantidade vendida : "))
#Atualizar o estoque
if nome_produto in estoque:
    if quantidade_vendida <= estoque[nome_produto]:
        estoque[nome_produto] = estoque[nome_produto] - quantidade_vendida
        print("Venda realizada com sucesso!! Camisa")

else:
    print("Produto não encontradao")

for produto,quantidade in estoque.items():
    print(f"{produto}| {quantidade}")
