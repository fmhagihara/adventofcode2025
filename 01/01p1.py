import io

file_path = "01/01p1_input.txt"
position = 50
zero_times = 0

with io.open(file_path, "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

for line in lines:
    print(line)
    # direction é a primeira letra da linha
    direction = line[0]
    # distance é o número que vem depois da direction
    distance = int(line[1:])
    # se distance for maior do que 100, remove tudo o que for maior que 100
    if (distance > 100):
        distance = distance % 100
    # atualiza a posição (R soma, L subtrai)
    if direction == "R":
        position += distance
    elif direction == "L":
        position -= distance
    if (position < 0):
        position = 100 + position
    if (position > 99):
        position = position - 100
    if (position == 0):
        zero_times += 1
    # Mostra a posição atual
    print("Current position:", position)

# Mostra a posição final e quantas vezes chegou a zero    
print("Final position:", position)
print("Times at zero:", zero_times)
