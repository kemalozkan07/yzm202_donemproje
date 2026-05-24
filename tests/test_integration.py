import pytest
from src.products import FizikselUrun, DijitalUrun
from src.cart import Sepet
from src.users import Musteri
from src.orders import SiparisYöneticisi
from src.exceptions import YetersizStokHatasi, YetersizBakiyeHatasi

# --- İKİLİ MODÜL ENTEGRASYON TESTLERİ (Sepet + Ürün) ---

def test_ikili_entegrasyon_sepete_urun_ekleme():
    """1. İkili Test: Sepet ve Ürün modüllerinin haberleşmesi."""
    sepet = Sepet()
    urun = FizikselUrun("P10", "Kulaklık", 200, 5, 0.4)
    sepet.urun_ekle(urun, 2)
    assert urun in sepet.urunler
    assert sepet.urunler[urun] == 2

def test_ikili_entegrasyon_yetersiz_stok_engelleme():
    """2. İkili Test: Sepetin, Ürün stoğunu kontrol edip hata fırlatması."""
    sepet = Sepet()
    urun = FizikselUrun("P11", "Masa", 1000, 2, 15.0)
    with pytest.raises(YetersizStokHatasi):
        sepet.urun_ekle(urun, 3)

def test_ikili_entegrasyon_ayni_urunu_tekrar_ekleme():
    """3. İkili Test: Aynı ürün sepete tekrar eklendiğinde miktarın toplanması."""
    sepet = Sepet()
    urun = DijitalUrun("D10", "Kurs", 50, 100, "link.com")
    sepet.urun_ekle(urun, 2)
    sepet.urun_ekle(urun, 3)
    assert sepet.urunler[urun] == 5


# --- 3 VE ÜZERİ MODÜL ENTEGRASYON TESTLERİ (Müşteri + Sepet + Ürün + Sipariş) ---

def test_uclu_entegrasyon_basarili_siparis():
    """1. Çoklu Test: Siparişin başarıyla tamamlanıp bakiye ve stoğun düşmesi."""
    musteri = Musteri("M1", "Ali", 500)
    sepet = Sepet()
    urun = FizikselUrun("P12", "Çanta", 100, 10, 1.0) # Kargo: 1.0 * 5.0 = 5.0
    
    sepet.urun_ekle(urun, 2) # Toplam: (100 * 2) + 5.0 = 205.0
    toplam = SiparisYöneticisi.siparis_tamamla(musteri, sepet)
    
    assert toplam == 205.0
    assert musteri.bakiye == 295.0  # 500 - 205
    assert urun.stok == 8  # 10 - 2

def test_uclu_entegrasyon_yetersiz_bakiye_stok_koruma():
    """2. Çoklu Test: Bakiye yetersizse işlemin iptal olup stokların korunması."""
    musteri = Musteri("M2", "Veli", 50)
    sepet = Sepet()
    urun = FizikselUrun("P13", "Ayakkabı", 200, 5, 1.2)
    
    sepet.urun_ekle(urun, 1)
    
    with pytest.raises(YetersizBakiyeHatasi):
        SiparisYöneticisi.siparis_tamamla(musteri, sepet)
        
    # Savunmacı programlama: Hata alındığı için stok eksilmemeli
    assert urun.stok == 5