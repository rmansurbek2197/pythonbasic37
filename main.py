def matndan_raqamlar_yigindisi(matn):
    raqamlar = []
    for belgi in matn:
        if belgi.isdigit():
            raqamlar.append(int(belgi))
    return sum(raqamlar)

def asosiy_funktsiya():
    print("Matndan barcha raqamlarni ajratib olib ularning yig'indisini hisoblaydigan dastur")
    while True:
        matn = input("Matn kiriting: ")
        if matn:
            yigindisi = matndan_raqamlar_yigindisi(matn)
            print(f"Matndagi raqamlar yig'indisi: {yigindisi}")
        else:
            print("Matn bo'sh bo'lishi mumkin emas")

def qo'shimcha_funktsiya():
    matn = "1234567890"
    yigindisi = matndan_raqamlar_yigindisi(matn)
    print(f"Test matndagi raqamlar yig'indisi: {yigindisi}")

def boshqa_funktsiya():
    matn = "Matn ichida 123 raqamlar bor"
    yigindisi = matndan_raqamlar_yigindisi(matn)
    print(f"Matn ichida raqamlar yig'indisi: {yigindisi}")

def yana_bir_funktsiya():
    matn = "Raqamsiz matn"
    yigindisi = matndan_raqamlar_yigindisi(matn)
    print(f"Raqamsiz matndagi raqamlar yig'indisi: {yigindisi}")

asosiy_funktsiya()
qo'shimcha_funktsiya()
boshqa_funktsiya()
yana_bir_funktsiya()

def hisobla(matn):
    yigindisi = matndan_raqamlar_yigindisi(matn)
    return yigindisi

def hisobla2(matn):
    yigindisi = matndan_raqamlar_yigindisi(matn)
    return yigindisi

print(hisobla("12345"))
print(hisobla2("67890"))