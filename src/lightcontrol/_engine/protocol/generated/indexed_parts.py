# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class IndexedParts(ReadWriteKaitaiStruct):
    """A standalone 0xaa/0x36 reply carries one flag byte per part.
    Indices run from zero.
    """
    def __init__(self, _io=None, _parent=None, _root=None):
        super(IndexedParts, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(2)
        if not self.header == b"\xAA\x36":
            raise kaitaistruct.ValidationNotEqualError(b"\xAA\x36", self.header, self._io, u"/seq/0")
        self._raw_body = self._io.read_bytes(17)
        _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
        self.body = IndexedParts.Flags(3, _io__raw_body, self, self._root)
        self.body._read()
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        self.body._fetch_instances()


    def _write__seq(self, io=None):
        super(IndexedParts, self)._write__seq(io)
        self._io.write_bytes(self.header)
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
        if len(self.header) != 2:
            raise kaitaistruct.ConsistencyError(u"header", 2, len(self.header))
        if not self.header == b"\xAA\x36":
            raise kaitaistruct.ValidationNotEqualError(b"\xAA\x36", self.header, None, u"/seq/0")
        if self.body._root != self._root:
            raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
        if self.body._parent != self:
            raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        if self.body.num_parts != 3:
            raise kaitaistruct.ConsistencyError(u"body", 3, self.body.num_parts)
        self._dirty = False

    class Flag(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(IndexedParts.Flag, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(IndexedParts.Flag, self)._write__seq(io)
            self._io.write_u1(self.value)


        def _check(self):
            self._dirty = False

        @property
        def enabled(self):
            if hasattr(self, '_m_enabled'):
                return self._m_enabled

            self._m_enabled = self.value == 1
            return getattr(self, '_m_enabled', None)

        def _invalidate_enabled(self):
            del self._m_enabled

    class Flags(ReadWriteKaitaiStruct):
        def __init__(self, num_parts, _io=None, _parent=None, _root=None):
            super(IndexedParts.Flags, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.num_parts = num_parts

        def _read(self):
            self.parts = []
            for i in range(self.num_parts):
                _t_parts = IndexedParts.Flag(self._io, self, self._root)
                try:
                    _t_parts._read()
                finally:
                    self.parts.append(_t_parts)

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.parts)):
                pass
                self.parts[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(IndexedParts.Flags, self)._write__seq(io)
            for i in range(len(self.parts)):
                pass
                self.parts[i]._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.parts) != self.num_parts:
                raise kaitaistruct.ConsistencyError(u"parts", self.num_parts, len(self.parts))
            for i in range(len(self.parts)):
                pass
                if self.parts[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parts", self._root, self.parts[i]._root)
                if self.parts[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parts", self, self.parts[i]._parent)

            self._dirty = False




IndexedParts.header = b'\xaa6'
