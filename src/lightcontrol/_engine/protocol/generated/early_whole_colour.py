# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import shared_values


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class EarlyWholeColour(ReadWriteKaitaiStruct):
    """The temperature byte is a flag, not a Kelvin value. When set, the companion
    RGB carries the temperature colour; direct RGB remains a separate field.
    """
    def __init__(self, _io=None, _parent=None, _root=None):
        super(EarlyWholeColour, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(3)
        if not self.header == b"\x33\x05\x02":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x02", self.header, self._io, u"/seq/0")
        self.body = EarlyWholeColour.Colour(self._io, self, self._root)
        self.body._read()
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        self.body._fetch_instances()


    def _write__seq(self, io=None):
        super(EarlyWholeColour, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self.body._write__seq(self._io)
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 3:
            raise kaitaistruct.ConsistencyError(u"header", 3, len(self.header))
        if not self.header == b"\x33\x05\x02":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x02", self.header, None, u"/seq/0")
        if self.body._root != self._root:
            raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
        if self.body._parent != self:
            raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        self._dirty = False

    class Colour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EarlyWholeColour.Colour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb_direct = shared_values.SharedValues.Rgb(self._io)
            self.rgb_direct._read()
            self.is_temperature = self._io.read_u1()
            if not self.is_temperature <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_temperature, self._io, u"/types/colour/seq/1")
            self.rgb_preview = shared_values.SharedValues.Rgb(self._io)
            self.rgb_preview._read()
            self.unknown_tail = self._io.read_bytes(9)
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()


        def _write__seq(self, io=None):
            super(EarlyWholeColour.Colour, self)._write__seq(io)
            self.rgb_direct._write__seq(self._io)
            self._io.write_u1(self.is_temperature)
            self.rgb_preview._write__seq(self._io)
            self._io.write_bytes(self.unknown_tail)


        def _check(self):
            if not self.is_temperature <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_temperature, None, u"/types/colour/seq/1")
            if len(self.unknown_tail) != 9:
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 9, len(self.unknown_tail))
            self._dirty = False




EarlyWholeColour.header = b'3\x05\x02'
EarlyWholeColour.Colour.unknown_tail = bytes(9)
