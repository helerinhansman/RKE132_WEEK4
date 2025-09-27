# Kirjuta Pythoni programm, mis kontrollib kliendi staatust tema kulutuste põhjal.
# Tingimused:
# Kui klient on kulutanud vähemalt 5000 €, siis tema staatus on Platinum.
# Kui klient on kulutanud vähemalt 1000 €, siis staatus on Gold.
# Kui klient on kulutanud vähemalt 500 €, siis staatus on Silver.
# Kui klient on kulutanud vähemalt 100 €, siis staatus on Bronze.
# Kui vähem kui 100 €, siis on ta Tavaline klient.

spent = int(input("kui palju sa raha meie juures kulutasid?"))

# if spent >= 5000:
#     print("platinum")
# elif spent >= 1000:
#     print("gold")
# elif spent >= 500:
#     print("silver")
# elif spent >= 100:
#     print("bronze")
# else:
#     print("regular customer")

if spent < 100:
    print("regular customer")
elif spent >= 100 and spent < 500:
    print("bronze")
elif spent >= 500 and spent < 1000:
    print("silver")
elif spent >= 1000 and spent < 5000:
    print("gold")
else:
    print("platinum")
