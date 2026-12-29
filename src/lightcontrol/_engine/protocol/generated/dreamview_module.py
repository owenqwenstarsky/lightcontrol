# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import dreamview
from . import framing
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class DreamviewModule(ReadWriteKaitaiStruct):

    class Selector(IntEnum):
        switch = 1
        brightness = 3
        same_brightness = 4
        members = 5
        saturation = 9
        sample = 10
        sound = 11
    def __init__(self, _io=None, _parent=None, _root=None):
        super(DreamviewModule, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
        self.module = self._io.read_bytes(1)
        if not self.module == b"\x60":
            raise kaitaistruct.ValidationNotEqualError(b"\x60", self.module, self._io, u"/seq/1")
        _on = self.header
        if _on == framing.Framing.Prefix.command:
            pass
            self._raw_body = self._io.read_bytes(17)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = DreamviewModule.Command(_io__raw_body, self, self._root)
            self.body._read()
        elif _on == framing.Framing.Prefix.query:
            pass
            self._raw_body = self._io.read_bytes(17)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = DreamviewModule.Query(_io__raw_body, self, self._root)
            self.body._read()
        else:
            pass
            self.body = self._io.read_bytes(17)
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        _on = self.header
        if _on == framing.Framing.Prefix.command:
            pass
            self.body._fetch_instances()
        elif _on == framing.Framing.Prefix.query:
            pass
            self.body._fetch_instances()
        else:
            pass


    def _write__seq(self, io=None):
        super(DreamviewModule, self)._write__seq(io)
        self._io.write_u1(int(self.header))
        self._io.write_bytes(self.module)
        _on = self.header
        if _on == framing.Framing.Prefix.command:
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
        elif _on == framing.Framing.Prefix.query:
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
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.module) != 1:
            raise kaitaistruct.ConsistencyError(u"module", 1, len(self.module))
        if not self.module == b"\x60":
            raise kaitaistruct.ValidationNotEqualError(b"\x60", self.module, None, u"/seq/1")
        _on = self.header
        if _on == framing.Framing.Prefix.command:
            pass
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        elif _on == framing.Framing.Prefix.query:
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

    class Command(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(DreamviewModule.Command, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(DreamviewModule.Selector, self._io.read_u1())
            if not isinstance(self.setting, DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, self._io, u"/types/command/seq/0")
            _on = self.setting
            if _on == DreamviewModule.Selector.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = dreamview.Dreamview.MemberLevel(_io__raw_body)
                self.body._read()
            elif _on == DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = dreamview.Dreamview.MemberConnection(_io__raw_body)
                self.body._read()
            elif _on == DreamviewModule.Selector.same_brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = dreamview.Dreamview.Flag(_io__raw_body)
                self.body._read()
            elif _on == DreamviewModule.Selector.sample:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = dreamview.Dreamview.Sample(_io__raw_body)
                self.body._read()
            elif _on == DreamviewModule.Selector.saturation:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = dreamview.Dreamview.Flag(_io__raw_body)
                self.body._read()
            elif _on == DreamviewModule.Selector.sound:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = dreamview.Dreamview.Sound(_io__raw_body)
                self.body._read()
            elif _on == DreamviewModule.Selector.switch:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = DreamviewModule.SwitchWrite(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == DreamviewModule.Selector.brightness:
                pass
                self.body._fetch_instances()
            elif _on == DreamviewModule.Selector.members:
                pass
                self.body._fetch_instances()
            elif _on == DreamviewModule.Selector.same_brightness:
                pass
                self.body._fetch_instances()
            elif _on == DreamviewModule.Selector.sample:
                pass
                self.body._fetch_instances()
            elif _on == DreamviewModule.Selector.saturation:
                pass
                self.body._fetch_instances()
            elif _on == DreamviewModule.Selector.sound:
                pass
                self.body._fetch_instances()
            elif _on == DreamviewModule.Selector.switch:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(DreamviewModule.Command, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            _on = self.setting
            if _on == DreamviewModule.Selector.brightness:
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
            elif _on == DreamviewModule.Selector.members:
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
            elif _on == DreamviewModule.Selector.same_brightness:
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
            elif _on == DreamviewModule.Selector.sample:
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
            elif _on == DreamviewModule.Selector.saturation:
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
            elif _on == DreamviewModule.Selector.sound:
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
            elif _on == DreamviewModule.Selector.switch:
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
            if not isinstance(self.setting, DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, None, u"/types/command/seq/0")
            _on = self.setting
            if _on == DreamviewModule.Selector.brightness:
                pass
            elif _on == DreamviewModule.Selector.members:
                pass
            elif _on == DreamviewModule.Selector.same_brightness:
                pass
            elif _on == DreamviewModule.Selector.sample:
                pass
            elif _on == DreamviewModule.Selector.saturation:
                pass
            elif _on == DreamviewModule.Selector.sound:
                pass
            elif _on == DreamviewModule.Selector.switch:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class Query(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(DreamviewModule.Query, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(DreamviewModule.Selector, self._io.read_u1())
            if not isinstance(self.setting, DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, self._io, u"/types/query/seq/0")
            if self.setting == DreamviewModule.Selector.switch:
                pass
                self.group_id = self._io.read_bytes(1)
                if not self.group_id == b"\x01":
                    raise kaitaistruct.ValidationNotEqualError(b"\x01", self.group_id, self._io, u"/types/query/seq/1")

            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/query/seq/2")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.setting == DreamviewModule.Selector.switch:
                pass

            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(DreamviewModule.Query, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            if self.setting == DreamviewModule.Selector.switch:
                pass
                self._io.write_bytes(self.group_id)

            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.setting, DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, None, u"/types/query/seq/0")
            if self.setting == DreamviewModule.Selector.switch:
                pass
                if len(self.group_id) != 1:
                    raise kaitaistruct.ConsistencyError(u"group_id", 1, len(self.group_id))
                if not self.group_id == b"\x01":
                    raise kaitaistruct.ValidationNotEqualError(b"\x01", self.group_id, None, u"/types/query/seq/1")

            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/query/seq/2")

            self._dirty = False


    class SwitchWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(DreamviewModule.SwitchWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.group_id = self._io.read_bytes(1)
            if not self.group_id == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.group_id, self._io, u"/types/switch_write/seq/1")
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(DreamviewModule.SwitchWrite, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.group_id)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.group_id) != 1:
                raise kaitaistruct.ConsistencyError(u"group_id", 1, len(self.group_id))
            if not self.group_id == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.group_id, None, u"/types/switch_write/seq/1")
            self._dirty = False




DreamviewModule.module = b'`'
DreamviewModule.Query.fixed_group_id = b'\x01'
DreamviewModule.SwitchWrite.group_id = b'\x01'
