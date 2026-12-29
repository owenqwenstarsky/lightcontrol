# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class CountedPaletteMusicSelector(ReadWriteKaitaiStruct):
    def __init__(self, _io=None, _parent=None, _root=None):
        super(CountedPaletteMusicSelector, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(3)
        if not self.header == b"\x33\x05\x13":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x13", self.header, self._io, u"/seq/0")
        self.mode = self._io.read_u1()
        self.sensitivity = self._io.read_u1()
        self.padding = self._io.read_bytes(14)
        if not self.padding == b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00":
            raise kaitaistruct.ValidationNotEqualError(b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00", self.padding, self._io, u"/seq/3")
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(CountedPaletteMusicSelector, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self._io.write_u1(self.mode)
        self._io.write_u1(self.sensitivity)
        self._io.write_bytes(self.padding)
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 3:
            raise kaitaistruct.ConsistencyError(u"header", 3, len(self.header))
        if not self.header == b"\x33\x05\x13":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x13", self.header, None, u"/seq/0")
        if len(self.padding) != 14:
            raise kaitaistruct.ConsistencyError(u"padding", 14, len(self.padding))
        if not self.padding == b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00":
            raise kaitaistruct.ValidationNotEqualError(b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00", self.padding, None, u"/seq/3")
        self._dirty = False



CountedPaletteMusicSelector.header = b'3\x05\x13'
CountedPaletteMusicSelector.padding = b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
