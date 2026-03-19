errores = 0
# Paso 1: solicitar contraseña valida
while True:
    password = input("Ingrese una contraseña: ")
    if password and password[0].isdigit():
        break
    else:
        print("La contraseña debe comenzar con un número. Intente nuevamente.")
        errores += 1
        if errores == 3:
            print("Demasiados intentos fallidos. fin del programa.")
            exit()
# Paso 2: confirmar contraseña
while True:
    confirmacion = input("Ingrese la contraseña nuevamente: ")
    if confirmacion == password:
        print("Contraseña correcta")
        break
    else:
        print("Las contraseñas no coinciden. Intente nuevamente.")
        errores += 1
        if errores == 3:
            print("Demasiados intentos fallidos. fin del programa.")
            break

