#convertendo celsius para fahrenheit
def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32

#convertendo km para milhas
def km_para_milhas(km):
    return km * 0.621371

#convertendo kg para libras
def kg_para_libras(kg):
    return kg * 2.20462

#menu de opções
while True:
    print("\n Escolha uma opção:")
    print("1. Converter Celsius para Fahrenheit")
    print("2. Converter Quilômetros para Milhas")
    print("3. Converter Quilogramas para Libras")
    print("0. Sair")




    #Verifica a opção e executa
    opcao = input ("Digite a opção desejada: ")


    if opcao == "1":
        c = float(input("Digite a temperatura em Celsius: "))
        f = celsius_para_fahrenheit(c)
        print(f"{c}°C é igual a {f}°F")




    elif opcao == "2":
        km = float(input("Digite a distância em quilômetros: "))
        milhas = km_para_milhas(km)
        print(f"{km} km é igual a {milhas} milhas")




    elif opcao == "3":
        kg = float(input("Digite o peso em quilogramas: "))
        libras = kg_para_libras(kg)
        print(f"{kg} kg é igual a {libras} libras")


    elif opcao == "0":
        print("Obrigado por usar o programa!")
        break