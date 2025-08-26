from animal import Dog          #импортируем класс Dog из файла animal.py
name = input("Введите имя собаки:")
age = float(input("Введите возраст собаки:"))
species = input("Введите разновидность:")
breed = input("Введите название породы:")
guard_status = input("Введите статус охраны:")
dog = Dog(name,age,species,breed,guard_status)
dog.info()
dog.guard_house()