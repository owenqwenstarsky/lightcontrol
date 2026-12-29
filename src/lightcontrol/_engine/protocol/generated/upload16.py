# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Upload16(ReadWriteKaitaiStruct):
    """A4 frames carry a little-endian index, payload and XOR checksum. The first
    payload is marker 01, a sixteen-bit frame count and subtype. The final index
    is FFFF; its frame is short when the payload does not fill it. An upload
    fitting in the first frame has a separate four-byte terminator.
    """
    def __init__(self, _io=None, _parent=None, _root=None):
        super(Upload16, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(Upload16, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class FrameBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Upload16.FrameBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u2le()
            _on = self.index
            if _on == 0:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = Upload16.Start(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.index
            if _on == 0:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(Upload16.FrameBody, self)._write__seq(io)
            self._io.write_u2le(self.index)
            _on = self.index
            if _on == 0:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    parent.write_bytes(self._raw_body)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(body)", 0, parent.size() - parent.pos())
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            else:
                pass
                self._io.write_bytes(self.body)
                if not self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"body", 0, self._io.size() - self._io.pos())


        def _check(self):
            _on = self.index
            if _on == 0:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class Header(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Upload16.Header, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.marker = self._io.read_bytes(1)
            if not self.marker == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.marker, self._io, u"/types/header/seq/0")
            self.frame_count = self._io.read_u2le()
            if not self.frame_count >= 2:
                raise kaitaistruct.ValidationLessThanError(2, self.frame_count, self._io, u"/types/header/seq/1")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Upload16.Header, self)._write__seq(io)
            self._io.write_bytes(self.marker)
            self._io.write_u2le(self.frame_count)


        def _check(self):
            if len(self.marker) != 1:
                raise kaitaistruct.ConsistencyError(u"marker", 1, len(self.marker))
            if not self.marker == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.marker, None, u"/types/header/seq/0")
            if not self.frame_count >= 2:
                raise kaitaistruct.ValidationLessThanError(2, self.frame_count, None, u"/types/header/seq/1")
            self._dirty = False


    class Start(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Upload16.Start, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = Upload16.Header(self._io, self, self._root)
            self.header._read()
            self.subtype = self._io.read_u1()
            self.content = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()


        def _write__seq(self, io=None):
            super(Upload16.Start, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_u1(self.subtype)
            self._io.write_bytes(self.content)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"content", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.header._root != self._root:
                raise kaitaistruct.ConsistencyError(u"header", self._root, self.header._root)
            if self.header._parent != self:
                raise kaitaistruct.ConsistencyError(u"header", self, self.header._parent)
            self._dirty = False




Upload16.Header.marker = b'\x01'
