# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import framing
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class LampPresets(ReadWriteKaitaiStruct):
    """One ordered list that mixes colours, scenes and section colours. The final byte is the
    XOR of bytes 0 through 18. This root is the shape the shared writer builds; each SKU
    schema declares which of its messages it accepts.
    """

    class PresetOperation(IntEnum):
        add = 3
        reorder = 4

    class SeparateOperation(IntEnum):
        count = 114
        colours = 115
        scenes = 116
        delete = 119
        reorder = 120
    def __init__(self, _io=None, _parent=None, _root=None):
        super(LampPresets, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
        _on = self.header
        if _on == framing.Framing.Prefix.bulk:
            pass
            self._raw_body = self._io.read_bytes(18)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = LampPresets.PresetQuery(_io__raw_body, self, self._root)
            self.body._read()
        elif _on == framing.Framing.Prefix.command:
            pass
            self._raw_body = self._io.read_bytes(18)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = LampPresets.Deletion(_io__raw_body, self, self._root)
            self.body._read()
        elif _on == framing.Framing.Prefix.query:
            pass
            self._raw_body = self._io.read_bytes(18)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = LampPresets.PageQuery(_io__raw_body, self, self._root)
            self.body._read()
        else:
            pass
            self.body = self._io.read_bytes(18)
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        _on = self.header
        if _on == framing.Framing.Prefix.bulk:
            pass
            self.body._fetch_instances()
        elif _on == framing.Framing.Prefix.command:
            pass
            self.body._fetch_instances()
        elif _on == framing.Framing.Prefix.query:
            pass
            self.body._fetch_instances()
        else:
            pass


    def _write__seq(self, io=None):
        super(LampPresets, self)._write__seq(io)
        self._io.write_u1(int(self.header))
        _on = self.header
        if _on == framing.Framing.Prefix.bulk:
            pass
            _io__raw_body = KaitaiStream(BytesIO(bytearray(18)))
            self._io.add_child_stream(_io__raw_body)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (18))
            def handler(parent, _io__raw_body=_io__raw_body):
                self._raw_body = _io__raw_body.to_byte_array()
                if len(self._raw_body) != 18:
                    raise kaitaistruct.ConsistencyError(u"raw(body)", 18, len(self._raw_body))
                parent.write_bytes(self._raw_body)
            _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.body._write__seq(_io__raw_body)
        elif _on == framing.Framing.Prefix.command:
            pass
            _io__raw_body = KaitaiStream(BytesIO(bytearray(18)))
            self._io.add_child_stream(_io__raw_body)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (18))
            def handler(parent, _io__raw_body=_io__raw_body):
                self._raw_body = _io__raw_body.to_byte_array()
                if len(self._raw_body) != 18:
                    raise kaitaistruct.ConsistencyError(u"raw(body)", 18, len(self._raw_body))
                parent.write_bytes(self._raw_body)
            _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.body._write__seq(_io__raw_body)
        elif _on == framing.Framing.Prefix.query:
            pass
            _io__raw_body = KaitaiStream(BytesIO(bytearray(18)))
            self._io.add_child_stream(_io__raw_body)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (18))
            def handler(parent, _io__raw_body=_io__raw_body):
                self._raw_body = _io__raw_body.to_byte_array()
                if len(self._raw_body) != 18:
                    raise kaitaistruct.ConsistencyError(u"raw(body)", 18, len(self._raw_body))
                parent.write_bytes(self._raw_body)
            _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.body._write__seq(_io__raw_body)
        else:
            pass
            self._io.write_bytes(self.body)
        self._io.write_u1(self.checksum)


    def _check(self):
        _on = self.header
        if _on == framing.Framing.Prefix.bulk:
            pass
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        elif _on == framing.Framing.Prefix.command:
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
            if len(self.body) != 18:
                raise kaitaistruct.ConsistencyError(u"body", 18, len(self.body))
        self._dirty = False

    class DeletePreset(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.DeletePreset, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            if not self.kind <= 2:
                raise kaitaistruct.ValidationGreaterThanError(2, self.kind, self._io, u"/types/delete_preset/seq/0")
            if self.kind == 0:
                pass
                self.white = self._io.read_u1()

            self.identifier = self._io.read_bytes((1 if self.kind == 2 else (3 if  ((self.kind == 0) and (self.white == 0))  else 2)))
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.kind == 0:
                pass



        def _write__seq(self, io=None):
            super(LampPresets.DeletePreset, self)._write__seq(io)
            self._io.write_u1(self.kind)
            if self.kind == 0:
                pass
                self._io.write_u1(self.white)

            self._io.write_bytes(self.identifier)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.kind <= 2:
                raise kaitaistruct.ValidationGreaterThanError(2, self.kind, None, u"/types/delete_preset/seq/0")
            if self.kind == 0:
                pass

            if len(self.identifier) != (1 if self.kind == 2 else (3 if  ((self.kind == 0) and (self.white == 0))  else 2)):
                raise kaitaistruct.ConsistencyError(u"identifier", (1 if self.kind == 2 else (3 if  ((self.kind == 0) and (self.white == 0))  else 2)), len(self.identifier))
            self._dirty = False


    class Deletion(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.Deletion, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = self._io.read_bytes(1)
            if not self.opcode == b"\x7C":
                raise kaitaistruct.ValidationNotEqualError(b"\x7C", self.opcode, self._io, u"/types/deletion/seq/0")
            self._raw_body = self._io.read_bytes(17)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = LampPresets.DeletePreset(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(LampPresets.Deletion, self)._write__seq(io)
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


        def _check(self):
            if len(self.opcode) != 1:
                raise kaitaistruct.ConsistencyError(u"opcode", 1, len(self.opcode))
            if not self.opcode == b"\x7C":
                raise kaitaistruct.ValidationNotEqualError(b"\x7C", self.opcode, None, u"/types/deletion/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class PageQuery(ReadWriteKaitaiStruct):
        """Group 0 asks how many presets there are; group 1 asks for a page of them."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PageQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = self._io.read_bytes(1)
            if not self.domain == b"\x7B":
                raise kaitaistruct.ValidationNotEqualError(b"\x7B", self.domain, self._io, u"/types/page_query/seq/0")
            self.group = self._io.read_u1()
            self.page = self._io.read_u1()
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(LampPresets.PageQuery, self)._write__seq(io)
            self._io.write_bytes(self.domain)
            self._io.write_u1(self.group)
            self._io.write_u1(self.page)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.domain) != 1:
                raise kaitaistruct.ConsistencyError(u"domain", 1, len(self.domain))
            if not self.domain == b"\x7B":
                raise kaitaistruct.ValidationNotEqualError(b"\x7B", self.domain, None, u"/types/page_query/seq/0")
            self._dirty = False


    class PresetColour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.white = self._io.read_u1()
            if self.white == 0:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            if self.white != 0:
                pass
                self.kelvin = self._io.read_u2be()

            if self.white != 0:
                pass
                self.reserved = self._io.read_u1()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.white == 0:
                pass
                self.rgb._fetch_instances()

            if self.white != 0:
                pass

            if self.white != 0:
                pass



        def _write__seq(self, io=None):
            super(LampPresets.PresetColour, self)._write__seq(io)
            self._io.write_u1(self.white)
            if self.white == 0:
                pass
                self.rgb._write__seq(self._io)

            if self.white != 0:
                pass
                self._io.write_u2be(self.kelvin)

            if self.white != 0:
                pass
                self._io.write_u1(self.reserved)



        def _check(self):
            if self.white == 0:
                pass

            if self.white != 0:
                pass

            if self.white != 0:
                pass

            self._dirty = False


    class PresetEdit(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetEdit, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.operation = KaitaiStream.resolve_enum(LampPresets.PresetOperation, self._io.read_u1())
            if not isinstance(self.operation, LampPresets.PresetOperation):
                raise kaitaistruct.ValidationNotInEnumError(self.operation, self._io, u"/types/preset_edit/seq/0")
            if self.operation == LampPresets.PresetOperation.reorder:
                pass
                self.num_entries = self._io.read_u1()

            self.entries = []
            for i in range((1 if self.operation == LampPresets.PresetOperation.add else self.num_entries)):
                _t_entries = LampPresets.PresetEntry(self._io, self, self._root)
                try:
                    _t_entries._read()
                finally:
                    self.entries.append(_t_entries)

            if  ((self.operation == LampPresets.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                self.scene = LampPresets.PresetSceneAdd(self._io, self, self._root)
                self.scene._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.operation == LampPresets.PresetOperation.reorder:
                pass

            for i in range(len(self.entries)):
                pass
                self.entries[i]._fetch_instances()

            if  ((self.operation == LampPresets.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                self.scene._fetch_instances()



        def _write__seq(self, io=None):
            super(LampPresets.PresetEdit, self)._write__seq(io)
            self._io.write_u1(int(self.operation))
            if self.operation == LampPresets.PresetOperation.reorder:
                pass
                self._io.write_u1(self.num_entries)

            for i in range(len(self.entries)):
                pass
                self.entries[i]._write__seq(self._io)

            if  ((self.operation == LampPresets.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                self.scene._write__seq(self._io)



        def _check(self):
            if not isinstance(self.operation, LampPresets.PresetOperation):
                raise kaitaistruct.ValidationNotInEnumError(self.operation, None, u"/types/preset_edit/seq/0")
            if self.operation == LampPresets.PresetOperation.reorder:
                pass

            if len(self.entries) != (1 if self.operation == LampPresets.PresetOperation.add else self.num_entries):
                raise kaitaistruct.ConsistencyError(u"entries", (1 if self.operation == LampPresets.PresetOperation.add else self.num_entries), len(self.entries))
            for i in range(len(self.entries)):
                pass
                if self.entries[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"entries", self._root, self.entries[i]._root)
                if self.entries[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"entries", self, self.entries[i]._parent)

            if  ((self.operation == LampPresets.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                if self.scene._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"scene", self._root, self.scene._root)
                if self.scene._parent != self:
                    raise kaitaistruct.ConsistencyError(u"scene", self, self.scene._parent)

            self._dirty = False


    class PresetEntry(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetEntry, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            if not self.kind <= 2:
                raise kaitaistruct.ValidationGreaterThanError(2, self.kind, self._io, u"/types/preset_entry/seq/0")
            if self.kind == 2:
                pass
                self.len_segments = self._io.read_u1()

            self.value = self._io.read_bytes((self.len_segments if self.kind == 2 else (2 if self.kind == 1 else 4)))
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.kind == 2:
                pass



        def _write__seq(self, io=None):
            super(LampPresets.PresetEntry, self)._write__seq(io)
            self._io.write_u1(self.kind)
            if self.kind == 2:
                pass
                self._io.write_u1(self.len_segments)

            self._io.write_bytes(self.value)


        def _check(self):
            if not self.kind <= 2:
                raise kaitaistruct.ValidationGreaterThanError(2, self.kind, None, u"/types/preset_entry/seq/0")
            if self.kind == 2:
                pass

            if len(self.value) != (self.len_segments if self.kind == 2 else (2 if self.kind == 1 else 4)):
                raise kaitaistruct.ConsistencyError(u"value", (self.len_segments if self.kind == 2 else (2 if self.kind == 1 else 4)), len(self.value))
            self._dirty = False


    class PresetGroup(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetGroup, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            self.num_positions = self._io.read_u1()
            if self.kind == 0:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            if self.kind != 0:
                pass
                self.brightness = self._io.read_u1()

            self.positions = []
            for i in range(self.num_positions):
                self.positions.append(self._io.read_u1())

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.kind == 0:
                pass
                self.rgb._fetch_instances()

            if self.kind != 0:
                pass

            for i in range(len(self.positions)):
                pass



        def _write__seq(self, io=None):
            super(LampPresets.PresetGroup, self)._write__seq(io)
            self._io.write_u1(self.kind)
            self._io.write_u1(self.num_positions)
            if self.kind == 0:
                pass
                self.rgb._write__seq(self._io)

            if self.kind != 0:
                pass
                self._io.write_u1(self.brightness)

            for i in range(len(self.positions)):
                pass
                self._io.write_u1(self.positions[i])



        def _check(self):
            if self.kind == 0:
                pass

            if self.kind != 0:
                pass

            if len(self.positions) != self.num_positions:
                raise kaitaistruct.ConsistencyError(u"positions", self.num_positions, len(self.positions))
            for i in range(len(self.positions)):
                pass

            self._dirty = False


    class PresetQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.command = self._io.read_bytes(1)
            if not self.command == b"\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x04", self.command, self._io, u"/types/preset_query/seq/0")
            self.padding = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(LampPresets.PresetQuery, self)._write__seq(io)
            self._io.write_bytes(self.command)
            self._io.write_bytes(self.padding)


        def _check(self):
            if len(self.command) != 1:
                raise kaitaistruct.ConsistencyError(u"command", 1, len(self.command))
            if not self.command == b"\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x04", self.command, None, u"/types/preset_query/seq/0")
            if len(self.padding) != 17:
                raise kaitaistruct.ConsistencyError(u"padding", 17, len(self.padding))
            self._dirty = False


    class PresetScene(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_code = self._io.read_u2le()
            self.music_code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(LampPresets.PresetScene, self)._write__seq(io)
            self._io.write_u2le(self.scene_code)
            self._io.write_u2le(self.music_code)


        def _check(self):
            self._dirty = False


    class PresetSceneAdd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetSceneAdd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.music_code = self._io.read_u2le()
            self.stored = LampPresets.StoredScene(self._io, self, self._root)
            self.stored._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.stored._fetch_instances()


        def _write__seq(self, io=None):
            super(LampPresets.PresetSceneAdd, self)._write__seq(io)
            self._io.write_u2le(self.music_code)
            self.stored._write__seq(self._io)


        def _check(self):
            if self.stored._root != self._root:
                raise kaitaistruct.ConsistencyError(u"stored", self._root, self.stored._root)
            if self.stored._parent != self:
                raise kaitaistruct.ConsistencyError(u"stored", self, self.stored._parent)
            self._dirty = False


    class PresetSegments(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.PresetSegments, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_groups = self._io.read_u1()
            self.groups = []
            for i in range(self.num_groups):
                _t_groups = LampPresets.PresetGroup(self._io, self, self._root)
                try:
                    _t_groups._read()
                finally:
                    self.groups.append(_t_groups)

            self.tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.groups)):
                pass
                self.groups[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(LampPresets.PresetSegments, self)._write__seq(io)
            self._io.write_u1(self.num_groups)
            for i in range(len(self.groups)):
                pass
                self.groups[i]._write__seq(self._io)

            self._io.write_bytes(self.tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.groups) != self.num_groups:
                raise kaitaistruct.ConsistencyError(u"groups", self.num_groups, len(self.groups))
            for i in range(len(self.groups)):
                pass
                if self.groups[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"groups", self._root, self.groups[i]._root)
                if self.groups[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"groups", self, self.groups[i]._parent)

            self._dirty = False


    class SeparateColours(ReadWriteKaitaiStruct):
        """Every colour, in order. The lamp has no command for changing just one."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.SeparateColours, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_bytes(1)
            if not self.kind == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.kind, self._io, u"/types/separate_colours/seq/0")
            self.num_colours = self._io.read_u1()
            self.colours = []
            for i in range(self.num_colours):
                self.colours.append(self._io.read_bytes(4))

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.colours)):
                pass



        def _write__seq(self, io=None):
            super(LampPresets.SeparateColours, self)._write__seq(io)
            self._io.write_bytes(self.kind)
            self._io.write_u1(self.num_colours)
            for i in range(len(self.colours)):
                pass
                self._io.write_bytes(self.colours[i])



        def _check(self):
            if len(self.kind) != 1:
                raise kaitaistruct.ConsistencyError(u"kind", 1, len(self.kind))
            if not self.kind == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.kind, None, u"/types/separate_colours/seq/0")
            if len(self.colours) != self.num_colours:
                raise kaitaistruct.ConsistencyError(u"colours", self.num_colours, len(self.colours))
            for i in range(len(self.colours)):
                pass
                if len(self.colours[i]) != 4:
                    raise kaitaistruct.ConsistencyError(u"colours", 4, len(self.colours[i]))

            self._dirty = False


    class SeparateFrame(ReadWriteKaitaiStruct):
        """Lamps that keep colours apart from scenes."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.SeparateFrame, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            self.opcode = self._io.read_u1()
            self.body = self._io.read_bytes(17)
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(LampPresets.SeparateFrame, self)._write__seq(io)
            self._io.write_u1(int(self.header))
            self._io.write_u1(self.opcode)
            self._io.write_bytes(self.body)
            self._io.write_u1(self.checksum)


        def _check(self):
            if len(self.body) != 17:
                raise kaitaistruct.ConsistencyError(u"body", 17, len(self.body))
            self._dirty = False


    class SeparateScene(ReadWriteKaitaiStruct):
        def __init__(self, len_music_code, _io=None, _parent=None, _root=None):
            super(LampPresets.SeparateScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.len_music_code = len_music_code

        def _read(self):
            self.kind = self._io.read_bytes(1)
            if not self.kind == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.kind, self._io, u"/types/separate_scene/seq/0")
            self.scene_code = self._io.read_u2le()
            self.music_code = self._io.read_bytes(self.len_music_code)
            self.stored = LampPresets.StoredScene(self._io, self, self._root)
            self.stored._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.stored._fetch_instances()


        def _write__seq(self, io=None):
            super(LampPresets.SeparateScene, self)._write__seq(io)
            self._io.write_bytes(self.kind)
            self._io.write_u2le(self.scene_code)
            self._io.write_bytes(self.music_code)
            self.stored._write__seq(self._io)


        def _check(self):
            if len(self.kind) != 1:
                raise kaitaistruct.ConsistencyError(u"kind", 1, len(self.kind))
            if not self.kind == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.kind, None, u"/types/separate_scene/seq/0")
            if len(self.music_code) != self.len_music_code:
                raise kaitaistruct.ConsistencyError(u"music_code", self.len_music_code, len(self.music_code))
            if self.stored._root != self._root:
                raise kaitaistruct.ConsistencyError(u"stored", self._root, self.stored._root)
            if self.stored._parent != self:
                raise kaitaistruct.ConsistencyError(u"stored", self, self.stored._parent)
            self._dirty = False


    class StoredScene(ReadWriteKaitaiStruct):
        """What the lamp plays with the scene. A scene it knows by its code alone has nothing to keep."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(LampPresets.StoredScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.subtype = self._io.read_u1()
            if self.subtype != 255:
                pass
                self.len_data = self._io.read_u2le()

            if self.subtype != 255:
                pass
                self.data = self._io.read_bytes(self.len_data)

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.subtype != 255:
                pass

            if self.subtype != 255:
                pass



        def _write__seq(self, io=None):
            super(LampPresets.StoredScene, self)._write__seq(io)
            self._io.write_u1(self.subtype)
            if self.subtype != 255:
                pass
                self._io.write_u2le(self.len_data)

            if self.subtype != 255:
                pass
                self._io.write_bytes(self.data)



        def _check(self):
            if self.subtype != 255:
                pass

            if self.subtype != 255:
                pass
                if len(self.data) != self.len_data:
                    raise kaitaistruct.ConsistencyError(u"data", self.len_data, len(self.data))

            self._dirty = False




LampPresets.SeparateColours.kind = b'\x02'
LampPresets.SeparateScene.kind = b'\x01'
LampPresets.PageQuery.domain = b'{'
LampPresets.Deletion.opcode = b'|'
LampPresets.PresetQuery.command = b'\x04'
LampPresets.PresetQuery.padding = bytes(17)
