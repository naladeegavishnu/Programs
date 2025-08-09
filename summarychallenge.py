options = input("Please choose your option from the list below: "
                "\n1:\t Learn python"
                "\n2:\t Learn java "
                "\n3:\t Go swimming"
                "\n4:\t Have dinner "
                "\n5:\t go to bed"
                "\n0:\t Exit")

while True:
    choice = input()

    if choice == "0":
        break
    elif choice in "12345":
        print("You choose {}".format(choice))

    else:
        options = input("Please choose your option from the list below: "
                        "\n1:\t Learn python"
                        "\n2:\t Learn java "
                        "\n3:\t Go swimming"
                        "\n4:\t Have dinner "
                        "\n5:\t go to bed"
                        "\n0:\t Exit")
