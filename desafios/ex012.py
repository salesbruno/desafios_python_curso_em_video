#Faça um algoritmo que leia o preço do um produto e mostre seu novo preço, com 5% de desconto.

preco = float(input('Qual o preco do produto? R$ '))
novo = preco - (preco * 5 / 100)
print('O produto custava R$ {:.2f}, agora com desconto de 5% custa R$ {:.2f}'.format(preco,novo))