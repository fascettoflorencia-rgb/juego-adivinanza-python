
import random


numero_secreto = random.randint(1,101)
cant_intentos=0
cant_max=5
adivinado = False

print("Bienvenido al juego!")

while not adivinado and cant_intentos<cant_max:
    entrada = input ("Ingrese un numero del 1 al 100: ")
    numero = int(entrada)

    if numero == numero_secreto: 
        print ("Felicitaciones ganaste!")
        adivinado = True
    elif numero<numero_secreto:
        print ("el numero es mayor al ingresado")
    else:
        print (" el numero es menor al ingresado")

    cant_intentos +=1

if not cant_intentos<cant_max:
    print (" No pudiste adivinar! Game OVER")









    

