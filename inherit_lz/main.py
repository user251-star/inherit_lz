import animal as p

def main():
    print('')


if __name__ == "__main__":
    animal = p.Animal("Тина", 6, "Пёсель")
    animal.make_sound()
    animal.info()
    print()

    dog = p.Dog("Чубасик", 5, "Собака", "Бульдог")
    dog.make_sound()
    dog.info()
    print()