print("Симуляция очереди")

ochered = []

while True:
    komanda = input("напишикоманду (add <имя> / next / show / exit): ")

    if komanda.startswith("add "):
        imya = komanda[4:]
        ochered.append(imya)
        print(imya, "добавлено в очередь")

    elif komanda == "next":
        if len(ochered) > 0:
            print(ochered[0], "обслужено")
            ochered.pop(0)
        else:
            print("очередь 0")

    elif komanda == "show":
        if len(ochered) > 0:
            print("очередь:", ochered)
        else:
            print("очередь пустая")

    elif komanda == "exit":
        print("досвидос")
        break

    else:
        print("Неверная команда.")
