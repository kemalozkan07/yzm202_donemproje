from src.products import Urun
from src.exceptions import YetersizStokHatasi, GecersizMiktarHatasi

class Sepet:
    """Sadece sepet işlemlerinden sorumlu sınıf (Single Responsibility)."""
    def __init__(self):
        self.urunler = {}  # {Urun: miktar}

    def urun_ekle(self, urun: Urun, miktar: int) -> None:
        if miktar <= 0:
            raise GecersizMiktarHatasi("Eklenecek miktar 0'dan büyük olmalı.")
        if urun.stok < miktar:
            raise YetersizStokHatasi(f"{urun.isim} için yeterli stok yok.")
        
        self.urunler[urun] = self.urunler.get(urun, 0) + miktar