class SerializableMixin:
    # mixin: menambah kemampuan objek <-> dict untuk disimpan ke JSON
    FIELDS = ()   # diisi oleh class pemakai

    def to_dict(self):
        data = {}
        for nama in self.FIELDS:
            data[nama] = getattr(self, nama)   # membaca lewat @property
        return data

    @classmethod
    def from_dict(cls, data):
        # constructor alternatif: kunci dict = nama parameter __init__
        return cls(**data)