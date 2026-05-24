from src.users import Musteri
from src.cart import Sepet

class SiparisYöneticisi:
    """Sipariş tamamlama ve entegrasyon işlemlerinden sorumlu sınıf."""
    @staticmethod
    def siparis_tamamla(musteri: Musteri, sepet: Sepet) -> float:
        """Birden fazla modülü birleştiren ana iş fonksiyonu."""
        toplam_tutar = 0.0
        for urun, miktar in sepet.urunler.items():
            toplam_tutar += (urun.fiyat * miktar) + urun.kargo_ucreti_hesapla()

        # Savunmacı kontrol ve bakiye düşüşü
        musteri.bakiye_dus(toplam_tutar)

        # Stok düşüşü
        for urun, miktar in sepet.urunler.items():
            urun.stok_guncelle(-miktar)

        return toplam_tutar