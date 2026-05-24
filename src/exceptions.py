class SistemHatasi(Exception):
    """Sistem genelindeki temel hata sınıfı."""
    pass

class YetersizStokHatasi(SistemHatasi):
    """Stok yetersiz olduğunda fırlatılır."""
    pass

class YetersizBakiyeHatasi(SistemHatasi):
    """Müşteri bakiyesi yetersiz olduğunda fırlatılır."""
    pass

class GecersizMiktarHatasi(SistemHatasi):
    """Giriş yapılan miktar veya fiyat geçersiz olduğunda fırlatılır."""
    pass