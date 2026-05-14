nome = input("Digite o nome:")
idade = int(input("Digite a idade: "))

if idade < 12:
    fase = "na infância"
elif idade < 18:
    fase = "na adolescência"
elif idade < 40:
    fase = "na fase adulta jovem"
elif idade < 60:
    fase = "na flor da idade"
else:
    fase = "na melhor idade"

    print(f"{nome} tem {idade} anos, está {fase}!")