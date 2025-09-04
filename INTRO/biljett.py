print("hej hur gammal är du?")
age = input()
age = int(age)

if age >= 1 and age < 13:
    print(" du ska har en barnbiljett det blir 75kr")

elif age >= 14 and age < 20:
    print("du ska har en ungdombiljett det blir 200kr")

elif age >= 21 and age < 64:
    print("du ska har en vuxenbiljett det blir 350kr")

elif age >= 65:
    print("du ska har en seniorbiljett det blir 250kr")

print("har en rolig kväll")