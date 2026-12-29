# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class LightCount(ReadWriteKaitaiStruct):

    class Action(IntEnum):
        start = 0
        locate = 1
        cancel = 3
        confirm = 4
    def __init__(self, _io=None, _parent=None, _root=None):
        super(LightCount, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(1)
        if not self.header == b"\x33":
            raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, self._io, u"/seq/0")
        self.opcode = self._io.read_bytes(1)
        if not self.opcode == b"\x46":
            raise kaitaistruct.ValidationNotEqualError(b"\x46", self.opcode, self._io, u"/seq/1")
        self._raw_body = self._io.read_bytes(17)
        _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
        self.body = LightCount.Operation(_io__raw_body, self, self._root)
        self.body._read()
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        self.body._fetch_instances()


    def _write__seq(self, io=None):
        super(LightCount, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self._io.write_bytes(self.opcode)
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
        if len(self.opcode) != 1:
            raise kaitaistruct.ConsistencyError(u"opcode", 1, len(self.opcode))
        if not self.opcode == b"\x46":
            raise kaitaistruct.ValidationNotEqualError(b"\x46", self.opcode, None, u"/seq/1")
        if self.body._root != self._root:
            raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
        if self.body._parent != self:
            raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        self._dirty = False

    class LocateBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LightCount.LocateBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.channel = self._io.read_bytes(1)
            if not self.channel == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.channel, self._io, u"/types/locate_body/seq/0")
            self.count = self._io.read_u2be()
            if not self.count >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.count, self._io, u"/types/locate_body/seq/1")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/locate_body/seq/2")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(LightCount.LocateBody, self)._write__seq(io)
            self._io.write_bytes(self.channel)
            self._io.write_u2be(self.count)
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.channel) != 1:
                raise kaitaistruct.ConsistencyError(u"channel", 1, len(self.channel))
            if not self.channel == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.channel, None, u"/types/locate_body/seq/0")
            if not self.count >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.count, None, u"/types/locate_body/seq/1")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/locate_body/seq/2")

            self._dirty = False


    class Operation(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LightCount.Operation, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.action = KaitaiStream.resolve_enum(LightCount.Action, self._io.read_u1())
            if not isinstance(self.action, LightCount.Action):
                raise kaitaistruct.ValidationNotInEnumError(self.action, self._io, u"/types/operation/seq/0")
            _on = self.action
            if _on == LightCount.Action.locate:
                pass
                self._raw_payload = self._io.read_bytes_full()
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = LightCount.LocateBody(_io__raw_payload, self, self._root)
                self.payload._read()
            else:
                pass
                self._raw_payload = self._io.read_bytes_full()
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = LightCount.ZeroBody(_io__raw_payload, self, self._root)
                self.payload._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.action
            if _on == LightCount.Action.locate:
                pass
                self.payload._fetch_instances()
            else:
                pass
                self.payload._fetch_instances()


        def _write__seq(self, io=None):
            super(LightCount.Operation, self)._write__seq(io)
            self._io.write_u1(int(self.action))
            _on = self.action
            if _on == LightCount.Action.locate:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    parent.write_bytes(self._raw_payload)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", 0, parent.size() - parent.pos())
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            else:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    parent.write_bytes(self._raw_payload)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", 0, parent.size() - parent.pos())
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)


        def _check(self):
            if not isinstance(self.action, LightCount.Action):
                raise kaitaistruct.ValidationNotInEnumError(self.action, None, u"/types/operation/seq/0")
            _on = self.action
            if _on == LightCount.Action.locate:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            else:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            self._dirty = False


    class ZeroBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LightCount.ZeroBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/zero_body/seq/0")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(LightCount.ZeroBody, self)._write__seq(io)
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/zero_body/seq/0")

            self._dirty = False




LightCount.header = b'3'
LightCount.opcode = b'F'
LightCount.LocateBody.channel = b'\x00'
