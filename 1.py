pets = {}

name = input("Введите имя питомца: ")
animal_type = input("Введите вид питомца: ")
age = int(input("Введите возраст питомца: "))
owner_name = input("Введите имя владельца: ")

pets[name] = {
    "Вид питомца": animal_type,
    "Возраст питомца": age,
    "Имя владельца": owner_name
}

if 11 <= age % 100 <= 14:
    age_text = f"{age} лет"
elif age % 10 == 1:
    age_text = f"{age} год"
elif 2 <= age % 10 <= 4:
    age_text = f"{age} года"
else:
    age_text = f"{age} лет"

for pet_name, pet_info in pets.items():
    print(f"Это {pet_info['Вид питомца']} по кличке \"{pet_name}\". Возраст питомца: {age_text}. Имя владельца: {pet_info['Имя владельца']}")