# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Upload(ReadWriteKaitaiStruct):
    """An upload is a run of 20-byte A3 frames: A3, a frame index (0xff on the final
    frame), 17 payload bytes and an XOR checksum. Reassembled payload bytes start
    with header and subtype, then the body, zero-padded to frame_count * 17.
    """
    def __init__(self, _io=None, _parent=None, _root=None):
        super(Upload, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(Upload, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class FrameBody(ReadWriteKaitaiStruct):
        """One frame after its A3 byte, without the checksum."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Upload.FrameBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u1()
            _on = self.index
            if _on == 0:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = Upload.Start(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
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
            super(Upload.FrameBody, self)._write__seq(io)
            self._io.write_u1(self.index)
            _on = self.index
            if _on == 0:
                pass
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
            else:
                pass
                self._io.write_bytes(self.body)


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
                if len(self.body) != 17:
                    raise kaitaistruct.ConsistencyError(u"body", 17, len(self.body))
            self._dirty = False


    class Header(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Upload.Header, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.marker = self._io.read_bytes(1)
            if not self.marker == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.marker, self._io, u"/types/header/seq/0")
            self.frame_count = self._io.read_u1()
            if not self.frame_count >= 2:
                raise kaitaistruct.ValidationLessThanError(2, self.frame_count, self._io, u"/types/header/seq/1")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Upload.Header, self)._write__seq(io)
            self._io.write_bytes(self.marker)
            self._io.write_u1(self.frame_count)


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
            super(Upload.Start, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = Upload.Header(self._io, self, self._root)
            self.header._read()
            self.subtype = self._io.read_u1()
            self.content = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()


        def _write__seq(self, io=None):
            super(Upload.Start, self)._write__seq(io)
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




Upload.Header.marker = b'\x01'
