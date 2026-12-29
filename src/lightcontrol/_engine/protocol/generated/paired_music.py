# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import selectors
from . import shared_values


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class PairedMusic(ReadWriteKaitaiStruct):
    def __init__(self, _io=None, _parent=None, _root=None):
        super(PairedMusic, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(3)
        if not self.header == b"\x33\x05\x13":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x13", self.header, self._io, u"/seq/0")
        self.body = PairedMusic.MusicWrite(self._io, self, self._root)
        self.body._read()
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        self.body._fetch_instances()


    def _write__seq(self, io=None):
        super(PairedMusic, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self.body._write__seq(self._io)
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 3:
            raise kaitaistruct.ConsistencyError(u"header", 3, len(self.header))
        if not self.header == b"\x33\x05\x13":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x13", self.header, None, u"/seq/0")
        if self.body._root != self._root:
            raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
        if self.body._parent != self:
            raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        self._dirty = False

    class MusicWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(PairedMusic.MusicWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = self._io.read_u1()
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/music_write/seq/1")
            if self.is_rhythm:
                pass
                self.style = self._io.read_u1()

            if self.is_base:
                pass
                self.fixed = self._io.read_u1()
                if not  ((self.fixed == 0) or (self.fixed == 1)) :
                    raise kaitaistruct.ValidationNotAnyOfError(self.fixed, self._io, u"/types/music_write/seq/3")

            if  ((self.is_base) and (self.fixed == 1)) :
                pass
                self.mask = KaitaiStream.resolve_enum(shared_values.SharedValues.BarMask, self._io.read_u1())
                if not isinstance(self.mask, shared_values.SharedValues.BarMask):
                    raise kaitaistruct.ValidationNotInEnumError(self.mask, self._io, u"/types/music_write/seq/4")

            if  ((self.is_base) and (self.fixed == 1)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.padding = self._io.read_bytes(self.len_padding)
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.is_rhythm:
                pass

            if self.is_base:
                pass

            if  ((self.is_base) and (self.fixed == 1)) :
                pass

            if  ((self.is_base) and (self.fixed == 1)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(PairedMusic.MusicWrite, self)._write__seq(io)
            self._io.write_u1(self.mode)
            self._io.write_u1(self.sensitivity)
            if self.is_rhythm:
                pass
                self._io.write_u1(self.style)

            if self.is_base:
                pass
                self._io.write_u1(self.fixed)

            if  ((self.is_base) and (self.fixed == 1)) :
                pass
                self._io.write_u1(int(self.mask))

            if  ((self.is_base) and (self.fixed == 1)) :
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.padding)


        def _check(self):
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/music_write/seq/1")
            if self.is_rhythm:
                pass

            if self.is_base:
                pass
                if not  ((self.fixed == 0) or (self.fixed == 1)) :
                    raise kaitaistruct.ValidationNotAnyOfError(self.fixed, None, u"/types/music_write/seq/3")

            if  ((self.is_base) and (self.fixed == 1)) :
                pass
                if not isinstance(self.mask, shared_values.SharedValues.BarMask):
                    raise kaitaistruct.ValidationNotInEnumError(self.mask, None, u"/types/music_write/seq/4")

            if  ((self.is_base) and (self.fixed == 1)) :
                pass

            if len(self.padding) != self.len_padding:
                raise kaitaistruct.ConsistencyError(u"padding", self.len_padding, len(self.padding))
            self._dirty = False

        @property
        def is_base(self):
            if hasattr(self, '_m_is_base'):
                return self._m_is_base

            self._m_is_base =  ((self.is_rhythm) or (self.mode == int(selectors.Selectors.MusicMode.energetic)) or (self.mode == int(selectors.Selectors.MusicMode.impact)) or (self.mode == int(selectors.Selectors.MusicMode.spray))) 
            return getattr(self, '_m_is_base', None)

        def _invalidate_is_base(self):
            del self._m_is_base
        @property
        def is_rhythm(self):
            if hasattr(self, '_m_is_rhythm'):
                return self._m_is_rhythm

            self._m_is_rhythm = self.mode == int(selectors.Selectors.MusicMode.rhythm)
            return getattr(self, '_m_is_rhythm', None)

        def _invalidate_is_rhythm(self):
            del self._m_is_rhythm
        @property
        def len_padding(self):
            if hasattr(self, '_m_len_padding'):
                return self._m_len_padding

            self._m_len_padding = ((14 - (1 if self.is_rhythm else 0)) - (1 if self.is_base else 0)) - (4 if  ((self.is_base) and (self.fixed == 1))  else 0)
            return getattr(self, '_m_len_padding', None)

        def _invalidate_len_padding(self):
            del self._m_len_padding



PairedMusic.header = b'3\x05\x13'
