real = float(input('Quanto dinheiro voce tem na carteira? R$ '))
dolar = real / 5.67
euro = real / 6.06
peso = real / 0.0035
print('Com R$ {:.2f} você pode comprar US$ {:.2f}'.format(real, dolar))
print('Com R$ {:.2f} você pode comprar EUR$ {:.2f}'.format(real, euro))
print('Com R$ {:.2f} você pode comprar ARS$ {:.2f}'.format(real, peso))