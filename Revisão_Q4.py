while True:
    op = int(input("Conversor de temperaturas\n1 - Converter de Celsius para Fahrenheit\n2 - Converter de Fahrenheit para Celsius\n3 - Sair\nEscolha uma opção: "))
    if op == 1:
        celsius = float(input("Digite a temperatura em Celsius: "))
        fahr = (celsius * 9/5) + 32
        print (f"\n{celsius}°C  em Fahrenheit fica {fahr}°F\n")
    elif op == 2:
        fahr = float(input("Digite a temperatura em Fahrenheit: "))
        celsius = (fahr - 32) * 5/9
        print(f"\n{fahr}°F em Celsius fica {celsius}°C\n")
    elif op == 3:
        print("Saindo...")
        break