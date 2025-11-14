animals = ["gato","perro","pez","raton"]
print("Lista inicial de animales: ",animals)

while True:
    new_animal = input("Ingresa un nuevo animal: ")
    animals.append(new_animal)
    print("Lista actualizada: ",animals)

    question = input("Deseas añadir un nuevo animal: SI/NO").lower()

    if question == "no":
        delete = input("Deseas borrar un animal? SI/NO").lower()
        if delete == "si":
            delete_animal = input("Que animal deseas borrar?: ".lower())
            if delete_animal in animals:
                animals.remove(delete_animal)
                print("El animal fue eleminado. La lista actual es: ",animals)
            else:
                print("Ese animal no esta en la lista.")
            print("Programa finalizado. Lista final ",animals)
        break