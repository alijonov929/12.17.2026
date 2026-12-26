avtomobillar = {
    "bmw": "Germany",
    "toyota": "Japan",
    "chevrolet": "USA",
    "hyundai": "South Korea",
    "ferrari": "Italy"
}

model = input("Modelni kiriting: ").lower()

if model in avtomobillar:
    print(f"{model.upper()} {avtomobillar[model]}da ishlab chiqarilgan")
else:
    print("Bunday mashina modeli mavjud emas")           




    talabalar = {
    "Ali": 85,
    "Vali": 55,
    "Hasan": 76,
    "Husan": 48,
    "Aziz": 92
}

for ism in list(talabalar.keys()):
    if talabalar[ism] < 60:
        del talabalar[ism]

print("60 balldan yuqori ball olgan talabalar:")
for ism, ball in talabalar.items():
    print(f"Talaba: {ism}, Ball: {ball}")