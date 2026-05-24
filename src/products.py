from abc import ABC, abstractmethod
from src.exceptions import GecersizMiktarHatasi

class Urun(ABC):
    """Soyut Ürün sınıfı (Kalıtım için temel)."""
    def __init__(self, urun_id: str, isim: str, fiyat: float, stok: int):
        if fiyat < 0 or stok < 0:
            raise GecersizMiktarHatasi("Fiyat veya stok negatif olamaz.")
        self.urun_id = urun_id
        self.isim = isim
        self.fiyat = fiyat
        self.stok = stok

    def stok_guncelle(self, miktar: int) -> None:
        """Stok miktarını güvenli bir şekilde günceller."""
        if self.stok + miktar < 0:
            raise GecersizMiktarHatasi("Stok miktarı negatif değerlere düşemez.")
        self.stok += miktar

    @abstractmethod
    def kargo_ucreti_hesapla(self) -> float:
        """Her ürün tipine göre özelleştirilecek soyut metot."""
        pass


class FizikselUrun(Urun):
    """Fiziksel ürünler için sınıf (Kalıtım kullanımı)."""
    def __init__(self, urun_id: str, isim: str, fiyat: float, stok: int, agirlik: float):
        super().__init__(urun_id, isim, fiyat, stok)
        self.agirlik = agirlik

    def kargo_ucreti_hesapla(self) -> float:
        # Ağırlığa göre kargo ücreti (Polimorfizm)
        return self.agirlik * 5.0


class DijitalUrun(Urun):
    """Dijital ürünler için sınıf (Kalıtım kullanımı)."""
    def __init__(self, urun_id: str, isim: str, fiyat: float, stok: int, indirme_linki: str):
        super().__init__(urun_id, isim, fiyat, stok)
        self.indirme_linki = indirme_linki

    def kargo_ucreti_hesapla(self) -> float:
        # Dijital ürünlerde kargo ücretsizdir
        return 0.0