# for n in range(0,100,1):
#    print(n)

meta = 100
dias = 0
soma = 0

for _ in range(7):
    entregas = int(input())
    soma += entregas
    if entregas >= meta:
        dias += 1

media = soma / 7

print(dias)
print(f"{media:.0f}")
