import random as rd 
class Animal:
    def __init__(self,name,age,species):
        self.name = name 
        self.age = age
        self.species = species 
    def make_sound(self):
        print("Издаёт звук")
    def info(self):
        print("Имя:",self.name)
        print("Возораст:",self.age)
        print("Рвзновидность:",self.species)
    def __del__(self):
        print("Объект удалён!")

class Dog(Animal):
    def __init__(self,name,age,species,breed,guard_status):
        super().__init__(name,age,species)
        self.breed = breed
        self.guard_status = guard_status
    def info(self):
         print("--Вся информация о собакет--")
         super().info()
         print("Порода:",self.breed)
         print("Статус охраны:",self.guard_status)
    def guard_house(self):
            print("Что делает собака?")
            if self.guard_status == 'да':
                print("Охраняет дом")
            elif self.guard_status == 'нет':
                print("Отдыхает") 
            else:
                print("Вы ввели не верный статус охраны!")