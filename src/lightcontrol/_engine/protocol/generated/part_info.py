# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class PartInfo(ReadWriteKaitaiStruct):
    def __init__(self, _io=None, _parent=None, _root=None):
        super(PartInfo, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(3)
        if not self.header == b"\xAA\x07\x08":
            raise kaitaistruct.ValidationNotEqualError(b"\xAA\x07\x08", self.header, self._io, u"/seq/0")
        self.padding = self._io.read_bytes(16)
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(PartInfo, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self._io.write_bytes(self.padding)
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 3:
            raise kaitaistruct.ConsistencyError(u"header", 3, len(self.header))
        if not self.header == b"\xAA\x07\x08":
            raise kaitaistruct.ValidationNotEqualError(b"\xAA\x07\x08", self.header, None, u"/seq/0")
        if len(self.padding) != 16:
            raise kaitaistruct.ConsistencyError(u"padding", 16, len(self.padding))
        self._dirty = False



PartInfo.header = b'\xaa\x07\x08'
PartInfo.padding = bytes(16)
