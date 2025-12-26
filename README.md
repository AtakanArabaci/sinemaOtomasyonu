# 🎬 Sinema Otomasyonu (Nesne Tabanlı Programlama)

Bu proje, Nesne Tabanlı Programlama (OOP) dersi kapsamında geliştirilen
**terminal tabanlı bir sinema otomasyon sistemidir**.

Proje Python dili ile yazılmıştır ve sinema salonu, film, seans ve bilet
işlemlerini nesne tabanlı bir yapı ile modellemektedir.

---

## 🚀 Özellikler

- Film ekleme
- Salon ekleme
- Seans oluşturma
- Koltuk bazlı bilet alma
- Bilet iptali
- Boş/dolu koltuk takibi
- Verilerin `.txt` dosyasında kalıcı olarak saklanması
- Terminal üzerinden kullanıcı etkileşimi

---

## 🧱 Kullanılan Sınıflar ve Görevleri

### 🎞️ Film Sınıfı
Bir filmin temel özelliklerini tutar:
- Film adı
- Süre
- Tür
- IMDB puanı
- Yönetmen

```python
class Film:
