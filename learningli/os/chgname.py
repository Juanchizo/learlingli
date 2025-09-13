import os

run = True
eliminate = False

archive = "home.txt"

if os.path.exists('inventory.txt'):
    print("Inventario Existe")
    
    contena = open("inventory.txt")
    archive = contena.read()
    contena.close()
    print("ArchiGuardado:", archive)
    
    while run:
        quest = input("Desea Borrar Todo? (y/n): ")
        if quest == "y":
            eliminate = True
            run = False
        elif quest == "n":
            run = False
        else:
            print("Eso no es respuesta\n")
            
else:
    init = open(archive, "x")
    init.close()
    print("Archivo Creado!")
    
if eliminate == False:
    introduce = input("\nNuevo nombre del archivo: ")
    introduce += ".txt"

    archivo = open("inventory.txt", "w")
    archivo.write(introduce)
    archivo.close()

    try:
        os.rename(archive, introduce)
        print("Archivo Renombrado!")
        
    except:
        os.remove("C:/Users/Pc/Desktop/Codiger/Python/learningli/os/" + archive)
        os.remove("C:/Users/Pc/Desktop/Codiger/Python/learningli/os/inventory.txt")
        print("Error")

else:
    os.remove("C:/Users/Pc/Desktop/Codiger/Python/learningli/os/" + archive)
    os.remove("C:/Users/Pc/Desktop/Codiger/Python/learningli/os/inventory.txt")