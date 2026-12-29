# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class EarlyCommands(ReadWriteKaitaiStruct):
    """20-byte command frame of lamps that predate the standard command language. The
    final byte is the XOR of bytes 0 through 18. Power, scene, DIY and video
    selectors are the standard ones; brightness is a register, and static colour
    and music have their own selectors. This root is the shape the writer builds;
    each SKU schema declares what it accepts. Delivery and rendering of these
    bodies have no device evidence yet.
    """

    class CommandOp(IntEnum):
        brightness = 4
        multi = 5

    class MultiSub(IntEnum):
        early_static_colour = 11
        early_music = 12

    class MusicMode(IntEnum):
        energetic = 0
        rolling = 2
        spectrum = 3
        rhythm_without_style = 4
        rhythm = 5
    def __init__(self, _io=None, _parent=None, _root=None):
        super(EarlyCommands, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(1)
        if not self.header == b"\x33":
            raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, self._io, u"/seq/0")
        self.opcode = KaitaiStream.resolve_enum(EarlyCommands.CommandOp, self._io.read_u1())
        _on = self.opcode
        if _on == EarlyCommands.CommandOp.brightness:
            pass
            self._raw_body = self._io.read_bytes(17)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = EarlyCommands.BrightnessRegister(_io__raw_body, self, self._root)
            self.body._read()
        elif _on == EarlyCommands.CommandOp.multi:
            pass
            self._raw_body = self._io.read_bytes(17)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = EarlyCommands.MultiCmd(_io__raw_body, self, self._root)
            self.body._read()
        else:
            pass
            self.body = self._io.read_bytes(17)
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        _on = self.opcode
        if _on == EarlyCommands.CommandOp.brightness:
            pass
            self.body._fetch_instances()
        elif _on == EarlyCommands.CommandOp.multi:
            pass
            self.body._fetch_instances()
        else:
            pass


    def _write__seq(self, io=None):
        super(EarlyCommands, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self._io.write_u1(int(self.opcode))
        _on = self.opcode
        if _on == EarlyCommands.CommandOp.brightness:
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
        elif _on == EarlyCommands.CommandOp.multi:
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
        if len(self.header) != 1:
            raise kaitaistruct.ConsistencyError(u"header", 1, len(self.header))
        if not self.header == b"\x33":
            raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, None, u"/seq/0")
        _on = self.opcode
        if _on == EarlyCommands.CommandOp.brightness:
            pass
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        elif _on == EarlyCommands.CommandOp.multi:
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

    class BrightnessRegister(ReadWriteKaitaiStruct):
        """A register the lamp scales to its own range, not a percentage."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EarlyCommands.BrightnessRegister, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.register = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes(self.tail_size)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(EarlyCommands.BrightnessRegister, self)._write__seq(io)
            self._io.write_u1(self.register)
            self._io.write_bytes(self.unknown_tail)


        def _check(self):
            if len(self.unknown_tail) != self.tail_size:
                raise kaitaistruct.ConsistencyError(u"unknown_tail", self.tail_size, len(self.unknown_tail))
            self._dirty = False

        @property
        def tail_size(self):
            if hasattr(self, '_m_tail_size'):
                return self._m_tail_size

            self._m_tail_size = 16
            return getattr(self, '_m_tail_size', None)

        def _invalidate_tail_size(self):
            del self._m_tail_size

    class MultiCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EarlyCommands.MultiCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(EarlyCommands.MultiSub, self._io.read_u1())
            _on = self.sub
            if _on == EarlyCommands.MultiSub.early_music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = EarlyCommands.MusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            else:
                pass
                self.sub_body = self._io.read_bytes(16)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.sub
            if _on == EarlyCommands.MultiSub.early_music:
                pass
                self.sub_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(EarlyCommands.MultiCmd, self)._write__seq(io)
            self._io.write_u1(int(self.sub))
            _on = self.sub
            if _on == EarlyCommands.MultiSub.early_music:
                pass
                _io__raw_sub_body = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_sub_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_sub_body=_io__raw_sub_body):
                    self._raw_sub_body = _io__raw_sub_body.to_byte_array()
                    if len(self._raw_sub_body) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(sub_body)", 16, len(self._raw_sub_body))
                    parent.write_bytes(self._raw_sub_body)
                _io__raw_sub_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.sub_body._write__seq(_io__raw_sub_body)
            else:
                pass
                self._io.write_bytes(self.sub_body)


        def _check(self):
            _on = self.sub
            if _on == EarlyCommands.MultiSub.early_music:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            else:
                pass
                if len(self.sub_body) != 16:
                    raise kaitaistruct.ConsistencyError(u"sub_body", 16, len(self.sub_body))
            self._dirty = False


    class MusicSelector(ReadWriteKaitaiStruct):
        """Only rhythm code 0x05 carries a calm flag. Energetic carries no fixed colour."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EarlyCommands.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(EarlyCommands.MusicMode, self._io.read_u1())
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/music_selector/seq/1")
            if self.mode_id == EarlyCommands.MusicMode.rhythm:
                pass
                self.is_calm = self._io.read_u1()
                if not self.is_calm <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.is_calm, self._io, u"/types/music_selector/seq/2")

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass
                self.has_fixed_colour = self._io.read_u1()
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, self._io, u"/types/music_selector/seq/3")

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes(self.tail_size)
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.mode_id == EarlyCommands.MusicMode.rhythm:
                pass

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(EarlyCommands.MusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.sensitivity)
            if self.mode_id == EarlyCommands.MusicMode.rhythm:
                pass
                self._io.write_u1(self.is_calm)

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass
                self._io.write_u1(self.has_fixed_colour)

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)


        def _check(self):
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/music_selector/seq/1")
            if self.mode_id == EarlyCommands.MusicMode.rhythm:
                pass
                if not self.is_calm <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.is_calm, None, u"/types/music_selector/seq/2")

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, None, u"/types/music_selector/seq/3")

            if self.mode_id != EarlyCommands.MusicMode.energetic:
                pass

            if len(self.unknown_tail) != self.tail_size:
                raise kaitaistruct.ConsistencyError(u"unknown_tail", self.tail_size, len(self.unknown_tail))
            self._dirty = False

        @property
        def tail_size(self):
            if hasattr(self, '_m_tail_size'):
                return self._m_tail_size

            self._m_tail_size = (14 if self.mode_id == EarlyCommands.MusicMode.energetic else (9 if self.mode_id == EarlyCommands.MusicMode.rhythm else 10))
            return getattr(self, '_m_tail_size', None)

        def _invalidate_tail_size(self):
            del self._m_tail_size



EarlyCommands.header = b'3'
