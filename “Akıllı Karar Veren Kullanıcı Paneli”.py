# 1. ADIM: Kullanıcıdan input al
yas = int(input("Yasinizi girin: "))
gelir = int(input("Aylik geliriniz: "))
kredi = int(input("Kredi skorunuz (0-100): "))
borc = input("Borç ödememe durumu (evet/hayir): ")

# 2. ADIM: Uygunluk kontrolü
# Yaş 18'den büyük VE gelir 5000'den büyükse uygun
if yas >= 18 and gelir >= 5000:
    uygun = True
else:
    uygun = False

# 3. ADIM: Risk hesapla
if kredi < 50:
    risk = "yüksek"
elif kredi < 70:
    risk = "orta"
else:
    risk = "düşük"

# 4. ADIM: Kritik durum kontrolü
# Borç varsa VE kredi skoru 60'tan düşükse durum kritiktir
if borc == "evet" and kredi < 60:
    kritik = True
else:
    kritik = False

# 5. ADIM: Final karar
if not uygun:
    print("❌ RED (Şartlar sağlanmiyor)")
elif kritik:
    print("🚨 İncelemeye gönderildi (Borç/Risk durumu)")
elif risk == "düşük":
    print("✅ ONAY")
elif risk == "orta":
    print("⚠️ Şartlionay")
else:
    print("❌ RED")