# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Advertisement(ReadWriteKaitaiStruct):
    """The manufacturer data a lamp broadcasts: the little-endian company ID's two
    bytes, then the payload.  A lamp's own data carries the magic 88 ec and its
    protocol ID (type, code).  Broadcast version 0 carries no usable protocol ID.
    The tail stays opaque.
    """
    def __init__(self, _io=None, _parent=None, _root=None):
        super(Advertisement, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.unknown_flag_high = self._io.read_bits_int_be(1) != 0
        self.encrypted = self._io.read_bits_int_be(1) != 0
        self.unknown_flags_middle = self._io.read_bits_int_be(2)
        self.broadcast_version = self._io.read_bits_int_be(4)
        self.magic = self._io.read_bytes(2)
        self.protocol_type = self._io.read_u2be()
        self.protocol_code = self._io.read_u1()
        self.unknown_tail = self._io.read_bytes_full()
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(Advertisement, self)._write__seq(io)
        self._io.write_bits_int_be(1, int(self.unknown_flag_high))
        self._io.write_bits_int_be(1, int(self.encrypted))
        self._io.write_bits_int_be(2, self.unknown_flags_middle)
        self._io.write_bits_int_be(4, self.broadcast_version)
        self._io.write_bytes(self.magic)
        self._io.write_u2be(self.protocol_type)
        self._io.write_u1(self.protocol_code)
        self._io.write_bytes(self.unknown_tail)
        if not self._io.is_eof():
            raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


    def _check(self):
        if len(self.magic) != 2:
            raise kaitaistruct.ConsistencyError(u"magic", 2, len(self.magic))
        self._dirty = False


