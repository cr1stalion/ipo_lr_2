class_1 = int(input("Введите кол-во учеников в 1 классе: "))
class_2 = int(input("Введите кол-во учеников в 2 классе: "))
class_3 = int(input("Введите кол-во учеников в 3 классе: "))

desks_1 = (class_1 + 1) // 2
desks_2 = (class_2 + 1) // 2
desks_3 = (class_3 + 1) // 2

all_desks = desks_1 + desks_2 + desks_3
print(f"Всего нужно {all_desks} парт")