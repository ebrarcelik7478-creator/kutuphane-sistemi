def kitaplari_goster(kitaplar):
    print("\n MEVCUT KİTAPLAR")
    print("-"* 40)
    for i in range(len(kitaplar)):
        print(f"{i +1}. {kitaplar[i]}")


def kitap_odunc_al(kitaplar, odunc_kitaplar):
    kitaplari_goster(kitaplar)
    secim = int(input("Ödünç almak istediğiniz kitabın numarası: "))

    if secim < 1 or secim > len(kitaplar):
        print("Hatalı seçim!")
        return
    
    secilen_kitap = kitaplar[secim - 1]

    if secilen_kitap in odunc_kitaplar:
        print("Bu kitap zaten ödünç alınmış!")
    else:
        odunc_kitaplar.append(secilen_kitap)
        print(secilen_kitap, "ödünç alıındı ✅")


def kitap_iade_et(odunc_kitaplar):
    if len(odunc_kitaplar) == 0:
        print("İada edilecek kitap yok.")
        return
    
    print("\n ÖDÜNÇ ALINAN KİTAPLAR")
    for i in range(len(odunc_kitaplar)):
        print(f"{i + 1}. {odunc_kitaplar[i]}")

    secim = int(input("İade edilecek kitabın numarası: "))

    if secim < 1 or secim > len(odunc_kitaplar):
        print("Hatalı seçim!")
    else:
        kitap = odunc_kitaplar.pop(secim - 1)
        print(kitap, "İade edildi ✅")



kitaplar = [
    "Kürk Mantolu Madonna",
    "Palto",
    "1984",
    "Çalıkuşu",
    "Tutunamayanlar"
]

odunc_kitaplar = []

while True:
    print("\n KÜTÜPHANE SİSTEMİ")
    print("1 - Kitapları Göster")
    print("2 - Kitap Ödünç Al")
    print("3 - Kitap İade Et")
    print("4 - Çıkış")

    secim = input("Seciminiz: ")

    if secim =="1":
        kitaplari_goster(kitaplar)

    elif secim == "2":
        kitap_odunc_al(kitaplar, odunc_kitaplar)

    elif secim == "3":
        kitap_iade_et(odunc_kitaplar)

    elif secim == "4":
        print("Sistemden çıkılıyor...")
        break

    else:
        print("Geçersiz seçim!")