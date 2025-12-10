import io

file_path = "01/01p1_input.txt"
position = 50
zero_times = 0

with io.open(file_path, "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

for line in lines:
    multiples = 0
    print(line)
    # direction é a primeira letra da linha
    direction = line[0]
    # distance é o número que vem depois da direction
    distance = int(line[1:])
    # se distance for maior do que 100, remove tudo o que for maior que 100
    # agora conta quantas vezes a distance foi maior que 100, e soma ao zero_times
    if (distance > 100):
        multiples = distance // 100
        distance = distance % 100
        zero_times += multiples
   
    # atualiza a posição (R soma, L subtrai). Quando a posição ultrapassa 0, conta como zero_times
    if direction == "R":
        position += distance
        if (position > 99):
            position = position - 100
            zero_times += 1            
    elif direction == "L":
        prev_position = position
        position -= distance
        if (position < 0):
            position = 100 + position
            if (prev_position != 0):
                zero_times += 1

        if (position == 0):
            zero_times += 1
        
    # Mostra a posição atual
    print("Current position:", position)
    print("Times at zero so far:", zero_times)

    # salva a posição atual em um arquivo de log
    with io.open("01/01p1_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(f"Line: {line}, Current position: {position}, Times at zero so far: {zero_times}\n")

# Mostra a posição final e quantas vezes chegou a zero    
print("Final position:", position)
print("Times at zero:", zero_times)
