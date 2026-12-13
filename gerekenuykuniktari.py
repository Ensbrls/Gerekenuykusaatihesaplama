def tekrar():

    print("-" * 50)
    yas = int(input("Yaşınızı Giriniz: "))
    uykumiktari = 0

    if yas < 10:
        uykumiktari = 10
    elif 10 <= yas < 18:
        uykumiktari = 9
    elif 18 <= yas < 60:
        uykumiktari = 8

    spor = input("Bugün Spor Yaptınız mı? (E/H): ").upper()
    if spor == "E":
        uykumiktari += 1

    issoru = input("Bugün İşte Çalıştınızmı? (E/H): ").upper()
    if issoru == "E":
        uykumiktari += 2

    print(f"\nUyumanız Gereken Miktar: {uykumiktari} saat\n")

    tsoru = input("Tekrar Hesaplamak İster Misiniz? (E/H): ").upper()
    if tsoru == "E":
        tekrar()
    else:
        print("Görüşürüz!")

tekrar()