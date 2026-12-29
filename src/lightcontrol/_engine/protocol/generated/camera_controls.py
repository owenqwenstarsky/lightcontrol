# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class CameraControls(ReadWriteKaitaiStruct):
    """20-byte command frames that tell a camera lamp how it is installed: which way the
    strip runs, where the camera sits, and whether colours blend between sections
    (the gradual register). The final byte is the XOR of bytes 0 through 18. This root
    is the shape the writer builds; each SKU schema declares what it accepts. These
    registers are tested on one lamp only; the value byte of each is 0 or 1, and the
    bytes after it stay opaque.
    """

    class CameraStatus(IntEnum):
        absent = 0
        healthy = 1
        incompatible = 2

    class CommandOp(IntEnum):
        strip_direction = 48
        camera_position = 49
        gradual = 163
    def __init__(self, _io=None, _parent=None, _root=None):
        super(CameraControls, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(1)
        if not self.header == b"\x33":
            raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, self._io, u"/seq/0")
        self.opcode = KaitaiStream.resolve_enum(CameraControls.CommandOp, self._io.read_u1())
        self._raw_body = self._io.read_bytes(17)
        _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
        self.body = CameraControls.ControlValue(_io__raw_body, self, self._root)
        self.body._read()
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        self.body._fetch_instances()


    def _write__seq(self, io=None):
        super(CameraControls, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self._io.write_u1(int(self.opcode))
        _io__raw_body = KaitaiStream(BytesIO(bytearray(17)))
        self._io.add_child_stream(_io__raw_body)
        _pos2 = self._io.pos()
        self._io.seek(self._io.pos() + (17))
        def handler(parent, _io__raw_body=_io__raw_body):
            self._raw_body = _io__raw_body.to_byte_array()
            if len(self._raw_body) != 17:
                raise kaitaistruct.ConsistencyError(u"raw(body)", 17, len(self._raw_body))
            parent.write_bytes(self._raw_body)
        _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
        self.body._write__seq(_io__raw_body)
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 1:
            raise kaitaistruct.ConsistencyError(u"header", 1, len(self.header))
        if not self.header == b"\x33":
            raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, None, u"/seq/0")
        if self.body._root != self._root:
            raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
        if self.body._parent != self:
            raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        self._dirty = False

    class ControlValue(ReadWriteKaitaiStruct):
        """Strip direction clockwise (0) or anticlockwise (1); camera at the top (0) or bottom (1); gradient off (0) or on (1)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(CameraControls.ControlValue, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(CameraControls.ControlValue, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False




CameraControls.header = b'3'
