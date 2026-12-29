# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class MaskedMusic(ReadWriteKaitaiStruct):

    class MusicMode(IntEnum):
        energetic = 16
        rhythm = 17
        spectrum = 18
        rolling = 19
    def __init__(self, _io=None, _parent=None, _root=None):
        super(MaskedMusic, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(3)
        if not self.header == b"\x33\x05\x11":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x11", self.header, self._io, u"/seq/0")
        self._raw_body = self._io.read_bytes(16)
        _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
        self.body = MaskedMusic.MusicSelector(_io__raw_body, self, self._root)
        self.body._read()
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        self.body._fetch_instances()


    def _write__seq(self, io=None):
        super(MaskedMusic, self)._write__seq(io)
        self._io.write_bytes(self.header)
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
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 3:
            raise kaitaistruct.ConsistencyError(u"header", 3, len(self.header))
        if not self.header == b"\x33\x05\x11":
            raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x11", self.header, None, u"/seq/0")
        if self.body._root != self._root:
            raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
        if self.body._parent != self:
            raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        self._dirty = False

    class MusicSelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(MaskedMusic.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(MaskedMusic.MusicMode, self._io.read_u1())
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/music_selector/seq/1")
            if self.mode_id == MaskedMusic.MusicMode.rhythm:
                pass
                self.style = self._io.read_u1()
                if not self.style <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.style, self._io, u"/types/music_selector/seq/2")

            self.has_fixed_colour = self._io.read_u1()
            if not self.has_fixed_colour <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, self._io, u"/types/music_selector/seq/3")
            if self.has_fixed_colour == 1:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.mode_id == MaskedMusic.MusicMode.rhythm:
                pass

            if self.has_fixed_colour == 1:
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(MaskedMusic.MusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.sensitivity)
            if self.mode_id == MaskedMusic.MusicMode.rhythm:
                pass
                self._io.write_u1(self.style)

            self._io.write_u1(self.has_fixed_colour)
            if self.has_fixed_colour == 1:
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/music_selector/seq/1")
            if self.mode_id == MaskedMusic.MusicMode.rhythm:
                pass
                if not self.style <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.style, None, u"/types/music_selector/seq/2")

            if not self.has_fixed_colour <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, None, u"/types/music_selector/seq/3")
            if self.has_fixed_colour == 1:
                pass

            self._dirty = False




MaskedMusic.header = b'3\x05\x11'
