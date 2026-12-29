# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import selectors
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class WholeMusic(ReadWriteKaitaiStruct):
    """Selector 0x03 is a lamp's only music mode, so it carries no mode code: any
    nonzero first byte chooses a fixed colour. Selector 0x0e starts with the
    mode code. Dynamic and soft can carry inline colour; bloom and shiny carry
    sensitivity only, with the other settings in the preceding upload.
    """

    class Selector(IntEnum):
        single = 3
        styled = 14
    def __init__(self, _io=None, _parent=None, _root=None):
        super(WholeMusic, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(2)
        if not self.header == b"\x33\x05":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05", self.header, self._io, u"/seq/0")
        self.selector = KaitaiStream.resolve_enum(WholeMusic.Selector, self._io.read_u1())
        if not isinstance(self.selector, WholeMusic.Selector):
            raise kaitaistruct.ValidationNotInEnumError(self.selector, self._io, u"/seq/1")
        _on = self.selector
        if _on == WholeMusic.Selector.single:
            pass
            self._raw_body = self._io.read_bytes(16)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = WholeMusic.SingleMusic(_io__raw_body, self, self._root)
            self.body._read()
        elif _on == WholeMusic.Selector.styled:
            pass
            self._raw_body = self._io.read_bytes(16)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = WholeMusic.StyledMusic(True, _io__raw_body, self, self._root)
            self.body._read()
        else:
            pass
            self.body = self._io.read_bytes(16)
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        _on = self.selector
        if _on == WholeMusic.Selector.single:
            pass
            self.body._fetch_instances()
        elif _on == WholeMusic.Selector.styled:
            pass
            self.body._fetch_instances()
        else:
            pass


    def _write__seq(self, io=None):
        super(WholeMusic, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self._io.write_u1(int(self.selector))
        _on = self.selector
        if _on == WholeMusic.Selector.single:
            pass
            _io__raw_body = KaitaiStream(BytesIO(bytearray(16)))
            self._io.add_child_stream(_io__raw_body)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (16))
            def handler(parent, _io__raw_body=_io__raw_body):
                self._raw_body = _io__raw_body.to_byte_array()
                if len(self._raw_body) != 16:
                    raise kaitaistruct.ConsistencyError(u"raw(body)", 16, len(self._raw_body))
                parent.write_bytes(self._raw_body)
            _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.body._write__seq(_io__raw_body)
        elif _on == WholeMusic.Selector.styled:
            pass
            _io__raw_body = KaitaiStream(BytesIO(bytearray(16)))
            self._io.add_child_stream(_io__raw_body)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (16))
            def handler(parent, _io__raw_body=_io__raw_body):
                self._raw_body = _io__raw_body.to_byte_array()
                if len(self._raw_body) != 16:
                    raise kaitaistruct.ConsistencyError(u"raw(body)", 16, len(self._raw_body))
                parent.write_bytes(self._raw_body)
            _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.body._write__seq(_io__raw_body)
        else:
            pass
            self._io.write_bytes(self.body)
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 2:
            raise kaitaistruct.ConsistencyError(u"header", 2, len(self.header))
        if not self.header == b"\x33\x05":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05", self.header, None, u"/seq/0")
        if not isinstance(self.selector, WholeMusic.Selector):
            raise kaitaistruct.ValidationNotInEnumError(self.selector, None, u"/seq/1")
        _on = self.selector
        if _on == WholeMusic.Selector.single:
            pass
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        elif _on == WholeMusic.Selector.styled:
            pass
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            if self.body.allow_uploaded_modes != True:
                raise kaitaistruct.ConsistencyError(u"body", True, self.body.allow_uploaded_modes)
        else:
            pass
            if len(self.body) != 16:
                raise kaitaistruct.ConsistencyError(u"body", 16, len(self.body))
        self._dirty = False

    class SingleMusic(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(WholeMusic.SingleMusic, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.colour_flag = self._io.read_u1()
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/single_music/seq/1")
            if self.has_fixed_colour:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_fixed_colour:
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(WholeMusic.SingleMusic, self)._write__seq(io)
            self._io.write_u1(self.colour_flag)
            self._io.write_u1(self.sensitivity)
            if self.has_fixed_colour:
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/single_music/seq/1")
            if self.has_fixed_colour:
                pass

            self._dirty = False

        @property
        def has_fixed_colour(self):
            if hasattr(self, '_m_has_fixed_colour'):
                return self._m_has_fixed_colour

            self._m_has_fixed_colour = self.colour_flag != 0
            return getattr(self, '_m_has_fixed_colour', None)

        def _invalidate_has_fixed_colour(self):
            del self._m_has_fixed_colour

    class StyledMusic(ReadWriteKaitaiStruct):
        def __init__(self, allow_uploaded_modes, _io=None, _parent=None, _root=None):
            super(WholeMusic.StyledMusic, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.allow_uploaded_modes = allow_uploaded_modes

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(selectors.Selectors.MusicMode, self._io.read_u1())
            _ = self.mode_id
            if not  ((self.has_inline_colour) or ( ((self.allow_uploaded_modes) and ( ((_ == selectors.Selectors.MusicMode.bloom) or (_ == selectors.Selectors.MusicMode.shiny)) )) )) :
                raise kaitaistruct.ValidationExprError(self.mode_id, self._io, u"/types/styled_music/seq/0")
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/styled_music/seq/1")
            if self.has_inline_colour:
                pass
                self.has_fixed_colour = self._io.read_u1()
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, self._io, u"/types/styled_music/seq/2")

            if  ((self.has_inline_colour) and (self.has_fixed_colour == 1)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_inline_colour:
                pass

            if  ((self.has_inline_colour) and (self.has_fixed_colour == 1)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(WholeMusic.StyledMusic, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.sensitivity)
            if self.has_inline_colour:
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  ((self.has_inline_colour) and (self.has_fixed_colour == 1)) :
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            _ = self.mode_id
            if not  ((self.has_inline_colour) or ( ((self.allow_uploaded_modes) and ( ((_ == selectors.Selectors.MusicMode.bloom) or (_ == selectors.Selectors.MusicMode.shiny)) )) )) :
                raise kaitaistruct.ValidationExprError(self.mode_id, None, u"/types/styled_music/seq/0")
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/styled_music/seq/1")
            if self.has_inline_colour:
                pass
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, None, u"/types/styled_music/seq/2")

            if  ((self.has_inline_colour) and (self.has_fixed_colour == 1)) :
                pass

            self._dirty = False

        @property
        def has_inline_colour(self):
            if hasattr(self, '_m_has_inline_colour'):
                return self._m_has_inline_colour

            self._m_has_inline_colour =  ((self.mode_id == selectors.Selectors.MusicMode.dynamic) or (self.mode_id == selectors.Selectors.MusicMode.soft)) 
            return getattr(self, '_m_has_inline_colour', None)

        def _invalidate_has_inline_colour(self):
            del self._m_has_inline_colour



WholeMusic.header = b'3\x05'
