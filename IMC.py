peso = float(input("digite seu peso"))
altura = float(input('digite sua altura'))

imc = peso /(altura+altura)

if imc <16: print (' magreza grave')

elif imc >16 and imc <17:
    print('magreza moderada')

elif imc >17 and imc <18.5 :
    print('magreza moderada')

elif imc >18.5 and imc <25:
    print('saudavel')

