from src.exceptions import GecersizMiktarHatasi

class Kullanici:
    """Temel kullanıcı sınıfı."""
    def __init__(self, kullanici_id: str, isim: str):
        self.kullanici_id = kullanici_id
        self.isim = isim


class Musteri(Kullanici):
    """Müşteri sınıfı (Kapsülleme içerir)."""
    def __init__(self, kullanici_id: str, isim: str, ilk_bakiye: float):
        super().__init__(kullanici_id, isim)
        if ilk_bakiye < 0:
            raise GecersizMiktarHatasi("İlk bakiye negatif olamaz.")
        # Kapsülleme: __bakiye private değişkendir, dışarıdan doğrudan değiştirilemez.
        self.__bakiye = ilk_bakiye

    @property
    def bakiye(self) -> float:
        """Bakiyeyi güvenli bir şekilde dışarıya okutur."""
        return self.__bakiye

    def bakiye_ekle(self, miktar: float) -> None:
        """Bakiyeyi güvenli bir şekilde artırır (Savunmacı Programlama)."""
        if miktar <= 0:
            raise GecersizMiktarHatasi("Eklenecek miktar sıfırdan büyük olmalıdır.")
        self.__bakiye += miktar

    def bakiye_dus(self, miktar: float) -> None:
        """Bakiyeyi güvenli bir şekilde azaltır."""
        if miktar <= 0:
            raise GecersizMiktarHatasi("Düşülecek miktar sıfırdan büyük olmalıdır.")
        if self.__bakiye - miktar < 0:
            from src.exceptions import YetersizBakiyeHatasi
            raise YetersizBakiyeHatasi("Yetersiz bakiye.")
        self.__bakiye -= miktar