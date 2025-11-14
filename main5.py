# nested = bersarang
# di dalam if / elif / else ada conditional

# CERITA HORROR

print("Once upon a time at XII PPLG 1")
print("Ada gitar misterius di meja.")
print("1. Mainkan")
print("2. Tinggalkan")
choice = int(input("= "))

if choice == 1:
    print("Kamu memainkan gitar.")
    print("Tiba-tiba muncul sosok hitam di belakang.")
    print("1. Sleding")
    print("2. Lari")
    choice = int(input("= "))
    if choice == 1:
        print("Ternyata cuma bayangan sendiri.")
        print("Kamu selamat.")
        print("GOOD END")
    elif choice == 2:
        print("Kamu lari dan jatuh ke tangga.")
        print("BAD END")
    else:
        print("Kamu bingung dan diam di tempat.")
        print("BAD END")

elif choice == 2:
    print("Kamu tinggalkan gitar.")
    print("Tiba-tiba muncul sosok putih pendek di depan.")
    print("1. Teriak")
    print("2. Lari")
    choice = int(input("= "))
    if choice == 1:
        print("Sosok itu ketawa dan menghilang.")
        print("Kamu lega tapi masih takut.")
        print("NORMAL END")
    elif choice == 2:
        print("Kamu lari ke luar kelas dan bertemu guru piket.")
        print("Guru bilang itu cuma boneka prakarya.")
        print("GOOD END")
    else:
        print("Kamu diam saja sampai pingsan.")
        print("BAD END")

else:
    print("Pilihan tidak dikenal.")
    print("Kamu malah tersesat di lorong sekolah.")
    print("BAD END")
