# smart-decision-system
A simple decision support system built with Python
# 🧠 Akıllı Karar Veren Kullanıcı Paneli

Bu proje, kullanıcıdan alınan verilere göre **otomatik karar veren basit bir karar destek sistemidir**.

## 🚀 Özellikler

* Kullanıcıdan veri alma (yaş, gelir, kredi skoru, borç durumu)
* Uygunluk kontrolü
* Risk analizi (düşük / orta / yüksek)
* Kritik durum tespiti
* Otomatik karar üretme:

  * ✅ Onay
  * ⚠️ Şartlı onay
  * 🚨 İnceleme
  * ❌ Red

## 🧩 Kullanılan Teknolojiler

* Python
* Koşul yapıları (if-else)
* Fonksiyonlar

## 📊 Karar Mantığı

* Yaş ≥ 18 ve gelir ≥ 5000 → uygun
* Kredi skoru:

  * 0-49 → yüksek risk
  * 50-69 → orta risk
  * 70+ → düşük risk
* Borç + düşük kredi → kritik durum

## ▶️ Nasıl Çalıştırılır?

```bash
python main.py
```

## 📌 Örnek Kullanım

```
Yaş: 25
Gelir: 7000
Kredi skoru: 75
Borç durumu: hayır
```

Çıktı:

```
✅ ONAY
```

## 🎯 Projenin Amacı

Bu proje, temel programlama kavramlarını kullanarak:

* Karar mekanizması kurmayı
* Koşullu yapıları uygulamayı
* Basit bir sistem tasarlamayı öğretir

## 🔮 Geliştirilebilir Alanlar

* GUI (arayüz) ekleme
* Veri kaydetme (database)
* Web uygulamasına çevirme (Flask/Django)
* Yapay zeka entegrasyonu

## 👩‍💻 Geliştirici

Esma Şişman
