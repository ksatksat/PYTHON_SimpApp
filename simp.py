# тип данных строка - string
imia = input("Vedite vashe imia: Naprimer Azamat ")
# тип данных целое число - int
vozrast = int(input("Vedite vash vozrast: Naprimer 45 "))
# тип данных дробное число - float
rost = float(input("Vedite vash rost: Naprimer 1.82 "))
# тип данных булево - bool
_input = input("Vedite *Ture* esli pol mujskoi, inache vedite *False*: ").strip().lower()
muj = _input == "true"
# тип данныйх коллекция - list
druzia = input("Vedite imena vashih drizei: Razdelite ih *,* Naprimer Bakyt, Manas, Akyl").split(',')
druzia = [imia.strip() for imia in druzia]
#funkcia
def predstavitsia(imia_, vozrast_, rost_, muj_, druzia_):
    #вывод в консоль
    print(f"Imia: {imia_}")
    print(f"Vozrast: {vozrast_}")
    print(f"Rost: {rost_}")
    if muj_ :
        print("Pol: Mujskoi")
    else:
        print("Pol: Jenskiy")
    #цикл чтобы выводить все имена друзей
    for n, dr in enumerate(druzia_, start=1):
        print(f"{n} - druga imia budet = {dr}")
# вызов функции
predstavitsia(imia, vozrast, rost, muj, druzia)
