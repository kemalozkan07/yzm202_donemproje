import pytest
from src.products import FizikselUrun, DijitalUrun
from src.cart import Sepet
from src.users import Musteri
from src.orders import SiparisYöneticisi
from src.exceptions import YetersizBakiyeHatasi

def test_sistem_senaryosu_1_kusursuz_alisveris_akisi():
    """Senaryo 1: Müşteri girer, ürünleri seçer ve sorunsuz alışveriş yapar."""
    musteri = Musteri("SYS1", "Hasan", 1000)
    telefon = FizikselUrun("P100", "Telefon", 800, 3, 0.5) # Kargo: 2.5
    oyun = DijitalUrun("D100", "Oyun", 50, 10, "url") # Kargo: 0
    
    sepet = Sepet()
    sepet.urun_ekle(telefon, 1)
    sepet.urun_ekle(oyun, 2)
    
    # Beklenen: (800*1 + 2.5) + (50*2 + 0) = 802.5 + 100 = 902.5
    odenen = SiparisYöneticisi.siparis_tamamla(musteri, sepet)
    
    assert odenen == 902.5
    assert musteri.bakiye == 97.5
    assert telefon.stok == 2
    assert oyun.stok == 8

def test_sistem_senaryosu_2_hatali_baslayip_duzeltilen_alisveris():
    """Senaryo 2: Parası yetmeyen müşterinin bakiye yükleyip işlemi bitirmesi."""
    musteri = Musteri("SYS2", "Zeynep", 100)
    kitap = FizikselUrun("P201", "Roman", 40, 5, 1.0) # Kargo: 5.0
    
    sepet = Sepet()
    sepet.urun_ekle(kitap, 3) # Beklenen tutar: (40*3) + 5.0 = 125.0
    
    # 1. Deneme: Parası yetmez, hata alır.
    with pytest.raises(YetersizBakiyeHatasi):
        SiparisYöneticisi.siparis_tamamla(musteri, sepet)
        
    # 2. Deneme: Müşteri para yükler ve tekrar dener.
    musteri.bakiye_ekle(50) # Bakiye 150 oldu
    odenen = SiparisYöneticisi.siparis_tamamla(musteri, sepet)
    
    assert odenen == 125.0
    assert musteri.bakiye == 25.0
    assert kitap.stok == 2