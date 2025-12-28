import json
import os

class Varlik:
    def __init__(self, ad):
        self.ad = ad


class Film(Varlik):
    def __init__(self, ad, sure, tur, imdb=0.0, yonetmen="Bilinmiyor"):
        super().__init__(ad)
        self.sure = sure
        self.tur = tur
        self.imdb = imdb
        self.yonetmen = yonetmen

    def __str__(self):
        return f"{self.ad} ({self.tur}, {self.sure} dk, IMDB: {self.imdb}, {self.yonetmen})"

    def to_dict(self):
        return {
            "ad": self.ad,
            "sure": self.sure,
            "tur": self.tur,
            "imdb": self.imdb,
            "yonetmen": self.yonetmen
        }

    @staticmethod
    def from_dict(d):
        return Film(
            d["ad"],
            d["sure"],
            d["tur"],
            d.get("imdb", 0.0),
            d.get("yonetmen", "Bilinmiyor")
        )


class Salon(Varlik):
    def __init__(self, ad, satir_sayisi, koltuk_sayisi):
        super().__init__(ad)
        self.satir_sayisi = satir_sayisi
        self.koltuk_sayisi = koltuk_sayisi

    def __str__(self):
        return f"{self.ad} - {self.satir_sayisi}x{self.koltuk_sayisi} koltuk"

    def to_dict(self):
        return {
            "ad": self.ad,
            "satir_sayisi": self.satir_sayisi,
            "koltuk_sayisi": self.koltuk_sayisi
        }

    @staticmethod
    def from_dict(d):
        return Salon(
            d["ad"],
            d["satir_sayisi"],
            d["koltuk_sayisi"]
        )


class Seans:
    def __init__(self, film, salon, saat, IMDB=None, yonetmen=None):
        self.film = film
        self.salon = salon
        self.saat = saat
        self.IMDB = film.imdb if IMDB is None else IMDB
        self.yonetmen = film.yonetmen if yonetmen is None else yonetmen
        self.koltuklar = [
            [False for _ in range(salon.koltuk_sayisi)]
            for _ in range(salon.satir_sayisi)
        ]

    def bos_koltuk_sayisi(self):
        bos = 0
        for satir in self.koltuklar:
            for koltuk in satir:
                if not koltuk:
                    bos += 1
        return bos

    def koltuklari_goster(self):
        print(f"\nSeans: {self.film.ad} - {self.saat} - Salon: {self.salon.ad}")
        print("X = Dolu, O = Boş")
        for i, satir in enumerate(self.koltuklar, start=1):
            satir_str = f"{i:02d} "
            for koltuk in satir:
                satir_str += ("X " if koltuk else "O ")
            print(satir_str)
        print()

    def bilet_al(self, satir_no, koltuk_no):
        satir_index = satir_no - 1
        koltuk_index = koltuk_no - 1

        if satir_index < 0 or satir_index >= self.salon.satir_sayisi:
            return False, "Geçersiz satır numarası."

        if koltuk_index < 0 or koltuk_index >= self.salon.koltuk_sayisi:
            return False, "Geçersiz koltuk numarası."

        if self.koltuklar[satir_index][koltuk_index]:
            return False, "Bu koltuk zaten dolu."

        self.koltuklar[satir_index][koltuk_index] = True
        return True, "Bilet başarıyla alındı."

    def bilet_iptal(self, satir_no, koltuk_no):
        satir_index = satir_no - 1
        koltuk_index = koltuk_no - 1

        if satir_index < 0 or satir_index >= self.salon.satir_sayisi:
            return False, "Geçersiz satır numarası."

        if koltuk_index < 0 or koltuk_index >= self.salon.koltuk_sayisi:
            return False, "Geçersiz koltuk numarası."

        if not self.koltuklar[satir_index][koltuk_index]:
            return False, "Bu koltuk zaten boş."

        self.koltuklar[satir_index][koltuk_index] = False
        return True, "Bilet iptal edildi, koltuk tekrar boş."

    # KAYIT İÇİN
    def to_dict(self):
        return {
            "film_ad": self.film.ad,
            "salon_ad": self.salon.ad,
            "saat": self.saat,
            "koltuklar": self.koltuklar
        }

    @staticmethod

    def from_dict(d, film_obj, salon_obj):
        s = Seans(film_obj, salon_obj, d["saat"])
        s.koltuklar = d["koltuklar"]
        return s


def guvenli_int_input(mesaj, hata_mesaji="Geçersiz giriş.", minimum=None, maksimum=None):
    while True:
        deger = input(mesaj)
        try:
            sayi = int(deger)
            if minimum is not None and sayi < minimum:
                print(hata_mesaji)
                continue
            if maksimum is not None and sayi > maksimum:
                print(hata_mesaji)
                continue
            return sayi
        except ValueError:
            print(hata_mesaji)


class SinemaSistemi:
    DOSYA_ADI = "sinema_data.txt"

    def __init__(self):
        self.filmler = []
        self.salonlar = []
        self.seanslar = []

        # Dosya varsa yükle, yoksa örnek veriyi basıp kaydet
        if not self.yukle():
            self.ornek_veri_ekle()
            self.kaydet()

    def ornek_veri_ekle(self):
        film1 = Film("Inception", 148, "Bilim Kurgu", 8.8, "Christopher Nolan")
        film2 = Film("The Dark Knight", 152, "Aksiyon", 9.1, "Christopher Nolan")
        film3 = Film("Interstellar", 169, "Bilim Kurgu", 8.7, "Christopher Nolan")
        film4 = Film("Oppenheimer", 180, "Gerilim", 8.3, "Christopher Nolan")
        film5 = Film("Recep İvedik", 123, "Komedi", 4.9, "Şahan Gökbakar")

        salon1 = Salon("Salon 1", 8, 12)
        salon2 = Salon("Salon 2", 8, 12)
        salon3 = Salon("Salon 3", 8, 12)
        salon4 = Salon("Salon 4", 8, 12)
        salon5 = Salon("Salon 5", 8, 12)

        self.filmler.extend([film1, film2, film3, film4, film5])
        self.salonlar.extend([salon1, salon2, salon3, salon4, salon5])

        seans1 = Seans(film1, salon1, "13.30")
        seans2 = Seans(film1, salon2, "16.00")
        seans3 = Seans(film2, salon3, "17.15")
        seans4 = Seans(film2, salon1, "19.30")
        seans5 = Seans(film3, salon4, "16.30")
        seans6 = Seans(film3, salon5, "21.00")
        seans7 = Seans(film4, salon2, "13.00")
        seans8 = Seans(film4, salon4, "21.30")
        seans9 = Seans(film5, salon3, "14.00")
        seans10 = Seans(film5, salon5, "18.00")

        self.seanslar.extend([seans1, seans2, seans3, seans4, seans5, seans6, seans7, seans8, seans9, seans10])

    # ========== KAYIT / YÜKLEME ==========
    def kaydet(self):
        data = {
            "filmler": [f.to_dict() for f in self.filmler],
            "salonlar": [s.to_dict() for s in self.salonlar],
            "seanslar": [se.to_dict() for se in self.seanslar],
        }
        with open(self.DOSYA_ADI, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def yukle(self):
        if not os.path.exists(self.DOSYA_ADI):
            return False

        try:
            with open(self.DOSYA_ADI, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            return False

        self.filmler = [Film.from_dict(d) for d in data.get("filmler", [])]
        self.salonlar = [Salon.from_dict(d) for d in data.get("salonlar", [])]

        film_map = {f.ad: f for f in self.filmler}
        salon_map = {s.ad: s for s in self.salonlar}

        self.seanslar = []
        for sd in data.get("seanslar", []):
            film_obj = film_map.get(sd["film_ad"])
            salon_obj = salon_map.get(sd["salon_ad"])
            if film_obj and salon_obj:
                self.seanslar.append(Seans.from_dict(sd, film_obj, salon_obj))

        return True

    # ========== MENÜ İŞLEMLERİ ==========
    def film_ekle(self):
        ad = input("Film adı: ")
        sure = guvenli_int_input("Süre (dk): ", "Geçersiz süre.", 1)
        tur = input("Tür: ")
        imdb = float(input("IMDB puanı (örn: 8.8): ") or "0.0")
        yonetmen = input("Yönetmen: ") or "Bilinmiyor"
        film = Film(ad, sure, tur, imdb, yonetmen)
        self.filmler.append(film)
        self.kaydet()
        print("Film eklendi.\n")

    def salon_ekle(self):
        ad = input("Salon adı: ")
        satir = guvenli_int_input("Satır sayısı: ", "Geçersiz satır sayısı.", 1)
        koltuk = guvenli_int_input("Satır başı koltuk sayısı: ", "Geçersiz koltuk sayısı.", 1)
        salon = Salon(ad, satir, koltuk)
        self.salonlar.append(salon)
        self.kaydet()
        print("Salon eklendi.\n")

    def seans_var_mi(self, salon, saat):
        for s in self.seanslar:
            if s.salon.ad == salon.ad and s.saat == saat:
                return True
        return False

    def seans_ekle(self):
        if not self.filmler or not self.salonlar:
            print("Önce film ve salon eklemelisiniz.\n")
            return

        print("\nFilmler:")
        for i, film in enumerate(self.filmler, start=1):
            print(f"{i}. {film}")
        film_secim = guvenli_int_input("Film seç (numara): ", "Geçersiz seçim.", 1, len(self.filmler))
        film = self.filmler[film_secim - 1]

        print("\nSalonlar:")
        for i, salon in enumerate(self.salonlar, start=1):
            print(f"{i}. {salon}")
        salon_secim = guvenli_int_input("Salon seç (numara): ", "Geçersiz seçim.", 1, len(self.salonlar))
        salon = self.salonlar[salon_secim - 1]

        saat = input("Seans saati (örn 18:30): ")

        if self.seans_var_mi(salon, saat):
            print("Bu salonda bu saatte zaten bir seans var.\n")
            return

        seans = Seans(film, salon, saat)
        self.seanslar.append(seans)
        self.kaydet()
        print("Seans eklendi.\n")

    def seanslari_listele(self):
        if not self.seanslar:
            print("Kayıtlı seans yok.\n")
            return

        print("\nSeanslar:")
        for i, seans in enumerate(self.seanslar, start=1):
            print(f"{i}. {seans.film} - {seans.saat} - {seans.salon.ad} (Boş koltuk: {seans.bos_koltuk_sayisi()})")
        print()

    def bilet_al_menu(self):
        if not self.seanslar:
            print("Seans yok.\n")
            return

        self.seanslari_listele()
        seans_no = guvenli_int_input("Bilet almak istediğiniz seans numarası: ", "Geçersiz seans.", 1, len(self.seanslar))
        seans = self.seanslar[seans_no - 1]
        seans.koltuklari_goster()

        satir = guvenli_int_input("Satır numarası: ", "Geçersiz giriş.", 1, seans.salon.satir_sayisi)
        koltuk = guvenli_int_input("Koltuk numarası: ", "Geçersiz giriş.", 1, seans.salon.koltuk_sayisi)

        basarili, mesaj = seans.bilet_al(satir, koltuk)
        print(mesaj + "\n")
        if basarili:
            self.kaydet()

    def bilet_iptal_menu(self):
        if not self.seanslar:
            print("Seans yok.\n")
            return

        self.seanslari_listele()
        seans_no = guvenli_int_input("Bilet iptal etmek istediğiniz seans numarası: ", "Geçersiz seans.", 1, len(self.seanslar))
        seans = self.seanslar[seans_no - 1]
        seans.koltuklari_goster()

        satir = guvenli_int_input("Satır numarası: ", "Geçersiz giriş.", 1, seans.salon.satir_sayisi)
        koltuk = guvenli_int_input("Koltuk numarası: ", "Geçersiz giriş.", 1, seans.salon.koltuk_sayisi)

        basarili, mesaj = seans.bilet_iptal(satir, koltuk)
        print(mesaj + "\n")
        if basarili:
            self.kaydet()

    def calistir(self):
        while True:
            print("=== SİNEMA OTOMASYONU ===")
            print("1) Seansları listele")
            print("2) Bilet al")
            print("3) Film ekle")
            print("4) Salon ekle")
            print("5) Seans ekle")
            print("6) Bilet iptali")
            print("0) Çıkış")
            secim = input("Seçim: ")

            if secim == "1":
                self.seanslari_listele()
            elif secim == "2":
                self.bilet_al_menu()
            elif secim == "3":
                self.film_ekle()
            elif secim == "4":
                self.salon_ekle()
            elif secim == "5":
                self.seans_ekle()
            elif secim == "6":
                self.bilet_iptal_menu()
            elif secim == "0":
                print("Çıkılıyor...")
                break
            else:
                print("Geçersiz seçim.\n")


if __name__ == "__main__":
    sistem = SinemaSistemi()
    sistem.calistir()