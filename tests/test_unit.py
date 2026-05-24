import pytest
from src.products import FizikselUrun, DijitalUrun
from src.users import Musteri
from src.exceptions import GecersizMiktarHatasi, YetersizBakiyeHatasi

# 1. Test: Eksi fiyat girilirse hata vermeli
def test_urun_negatif_fiyat_hatasi():
    with pytest.raises(GecersizMiktarHatasi):
        FizikselUrun("P1", "Laptop", -100, 5, 2.5)

# 2. Test: Eksi stok girilirse hata vermeli
def test_urun_negatif_stok_hatasi():
    with pytest.raises(GecersizMiktarHatasi):
        DijitalUrun("D1", "E-Kitap", 19.99, -1, "link.com")

# 3. Test: Fiziksel ürün kargo hesaplaması doğru olmalı (Ağırlık * 5.0)
def test_fiziksel_urun_kargo_ucreti():
    urun = FizikselUrun("P2", "Kitap", 50, 10, 2.0)
    assert urun.kargo_ucreti_hesapla() == 10.0

# 4. Test: Dijital ürün kargo ücreti her zaman 0 olmalı (Polimorfizm)
def test_dijital_urun_kargo_ucreti():
    urun = DijitalUrun("D2", "Yazılım", 499.99, 100, "download.com")
    assert urun.kargo_ucreti_hesapla() == 0.0

# 5. Test: Stok başarılı bir şekilde güncellenmeli
def test_stok_artirimi_basarili():
    urun = FizikselUrun("P3", "Klavye", 150, 5, 0.5)
    urun.stok_guncelle(3)
    assert urun.stok == 8

# 6. Test: Stok eksi değerlere düşmeye çalışırsa engellenmeli
def test_stok_negatife_dusme_hatasi():
    urun = FizikselUrun("P4", "Fare", 80, 5, 0.2)
    with pytest.raises(GecersizMiktarHatasi):
        urun.stok_guncelle(-10)

# 7. Test: Müşteri eksi bakiye ile oluşturulamaz
def test_musteri_negatif_bakiye_hatasi():
    with pytest.raises(GecersizMiktarHatasi):
        Musteri("U1", "Ahmet", -50)

# 8. Test: Müşteriye başarılı bakiye ekleme (Kapsülleme testi)
def test_musteri_bakiye_ekleme():
    musteri = Musteri("U2", "Mehmet", 100)
    musteri.bakiye_ekle(50)
    assert musteri.bakiye == 150

# 9. Test: Müşteriye eksi bakiye eklenmeye çalışılırsa hata vermeli
def test_musteri_gecersiz_bakiye_ekleme_hatasi():
    musteri = Musteri("U3", "Can", 100)
    with pytest.raises(GecersizMiktarHatasi):
        musteri.bakiye_ekle(-10)

# 10. Test: Yetersiz bakiye durumunda doğru hata (Exception) fırlatılmalı
def test_musteri_yetersiz_bakiye_hatasi():
    musteri = Musteri("U4", "Ayşe", 30)
    with pytest.raises(YetersizBakiyeHatasi):
        musteri.bakiye_dus(40)