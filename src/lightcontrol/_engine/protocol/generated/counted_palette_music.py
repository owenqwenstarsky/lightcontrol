# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class CountedPaletteMusic(ReadWriteKaitaiStruct):

    class OutdoorMode(IntEnum):
        shiny = 49
        hopping = 72
        jumping = 74
        firefly = 81
        rolling = 113

    class PanelMode(IntEnum):
        meteor = 81
        splash = 132
        spring = 133
        ripple = 146
        orbit = 163

    class Rotation(IntEnum):
        clockwise = 0
        counterclockwise = 1
    def __init__(self, _io=None, _parent=None, _root=None):
        super(CountedPaletteMusic, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(CountedPaletteMusic, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class BackgroundBrightness(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(CountedPaletteMusic.BackgroundBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.background = shared_values.SharedValues.Rgb(self._io)
            self.background._read()
            self.relative_brightness = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.background._fetch_instances()


        def _write__seq(self, io=None):
            super(CountedPaletteMusic.BackgroundBrightness, self)._write__seq(io)
            self.background._write__seq(self._io)
            self._io.write_u1(self.relative_brightness)


        def _check(self):
            self._dirty = False


    class Direction(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(CountedPaletteMusic.Direction, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.direction = KaitaiStream.resolve_enum(CountedPaletteMusic.Rotation, self._io.read_u1())
            if not isinstance(self.direction, CountedPaletteMusic.Rotation):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, self._io, u"/types/direction/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(CountedPaletteMusic.Direction, self)._write__seq(io)
            self._io.write_u1(int(self.direction))


        def _check(self):
            if not isinstance(self.direction, CountedPaletteMusic.Rotation):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, None, u"/types/direction/seq/0")
            self._dirty = False


    class Empty(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(CountedPaletteMusic.Empty, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            pass
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(CountedPaletteMusic.Empty, self)._write__seq(io)


        def _check(self):
            self._dirty = False


    class Outdoor(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(CountedPaletteMusic.Outdoor, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(CountedPaletteMusic.OutdoorMode, self._io.read_u1())
            if not isinstance(self.mode, CountedPaletteMusic.OutdoorMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/outdoor/seq/0")
            self.num_palette = self._io.read_u1()
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            _on = self.mode
            if _on == CountedPaletteMusic.OutdoorMode.firefly:
                pass
                self.tail = CountedPaletteMusic.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.OutdoorMode.hopping:
                pass
                self.tail = CountedPaletteMusic.BackgroundBrightness(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.OutdoorMode.jumping:
                pass
                self.tail = CountedPaletteMusic.Direction(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.OutdoorMode.rolling:
                pass
                self.tail = CountedPaletteMusic.Direction(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.OutdoorMode.shiny:
                pass
                self.tail = CountedPaletteMusic.OutdoorShiny(self._io, self, self._root)
                self.tail._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/outdoor/seq/4")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            _on = self.mode
            if _on == CountedPaletteMusic.OutdoorMode.firefly:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.OutdoorMode.hopping:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.OutdoorMode.jumping:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.OutdoorMode.rolling:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.OutdoorMode.shiny:
                pass
                self.tail._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(CountedPaletteMusic.Outdoor, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            _on = self.mode
            if _on == CountedPaletteMusic.OutdoorMode.firefly:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.OutdoorMode.hopping:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.OutdoorMode.jumping:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.OutdoorMode.rolling:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.OutdoorMode.shiny:
                pass
                self.tail._write__seq(self._io)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.mode, CountedPaletteMusic.OutdoorMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/outdoor/seq/0")
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            _on = self.mode
            if _on == CountedPaletteMusic.OutdoorMode.firefly:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.OutdoorMode.hopping:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.OutdoorMode.jumping:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.OutdoorMode.rolling:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.OutdoorMode.shiny:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/outdoor/seq/4")

            self._dirty = False


    class OutdoorShiny(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(CountedPaletteMusic.OutdoorShiny, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.minimum_brightness = self._io.read_u1()
            self.maximum_brightness = self._io.read_u1()
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(CountedPaletteMusic.OutdoorShiny, self)._write__seq(io)
            self._io.write_u1(self.minimum_brightness)
            self._io.write_u1(self.maximum_brightness)
            self._io.write_u1(self.speed)


        def _check(self):
            self._dirty = False


    class Panel(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(CountedPaletteMusic.Panel, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(CountedPaletteMusic.PanelMode, self._io.read_u1())
            if not isinstance(self.mode, CountedPaletteMusic.PanelMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/panel/seq/0")
            self.num_palette = self._io.read_u1()
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            _on = self.mode
            if _on == CountedPaletteMusic.PanelMode.meteor:
                pass
                self.tail = CountedPaletteMusic.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.PanelMode.orbit:
                pass
                self.tail = CountedPaletteMusic.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.PanelMode.ripple:
                pass
                self.tail = CountedPaletteMusic.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.PanelMode.splash:
                pass
                self.tail = CountedPaletteMusic.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == CountedPaletteMusic.PanelMode.spring:
                pass
                self.tail = CountedPaletteMusic.Empty(self._io, self, self._root)
                self.tail._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/panel/seq/4")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            _on = self.mode
            if _on == CountedPaletteMusic.PanelMode.meteor:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.PanelMode.orbit:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.PanelMode.ripple:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.PanelMode.splash:
                pass
                self.tail._fetch_instances()
            elif _on == CountedPaletteMusic.PanelMode.spring:
                pass
                self.tail._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(CountedPaletteMusic.Panel, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            _on = self.mode
            if _on == CountedPaletteMusic.PanelMode.meteor:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.PanelMode.orbit:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.PanelMode.ripple:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.PanelMode.splash:
                pass
                self.tail._write__seq(self._io)
            elif _on == CountedPaletteMusic.PanelMode.spring:
                pass
                self.tail._write__seq(self._io)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.mode, CountedPaletteMusic.PanelMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/panel/seq/0")
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            _on = self.mode
            if _on == CountedPaletteMusic.PanelMode.meteor:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.PanelMode.orbit:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.PanelMode.ripple:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.PanelMode.splash:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == CountedPaletteMusic.PanelMode.spring:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/panel/seq/4")

            self._dirty = False




CountedPaletteMusic.PanelMode.body = CountedPaletteMusic.Panel
CountedPaletteMusic.Panel.layouts = {
    CountedPaletteMusic.PanelMode.splash: (CountedPaletteMusic.Empty, {}, 0),
    CountedPaletteMusic.PanelMode.orbit: (CountedPaletteMusic.Empty, {}, 0),
    CountedPaletteMusic.PanelMode.ripple: (CountedPaletteMusic.Empty, {}, 0),
    CountedPaletteMusic.PanelMode.spring: (CountedPaletteMusic.Empty, {}, 0),
    CountedPaletteMusic.PanelMode.meteor: (CountedPaletteMusic.Empty, {}, 0),
}

CountedPaletteMusic.OutdoorMode.body = CountedPaletteMusic.Outdoor
CountedPaletteMusic.Outdoor.layouts = {
    CountedPaletteMusic.OutdoorMode.shiny: (CountedPaletteMusic.OutdoorShiny, {'minimum_brightness': int, 'maximum_brightness': int, 'speed': int}, 3),
    CountedPaletteMusic.OutdoorMode.jumping: (CountedPaletteMusic.Direction, {'direction': CountedPaletteMusic.Rotation}, 1),
    CountedPaletteMusic.OutdoorMode.hopping: (CountedPaletteMusic.BackgroundBrightness, {'background': tuple, 'relative_brightness': int}, 1 + 1 * shared_values.SharedValues().rgb_size),
    CountedPaletteMusic.OutdoorMode.firefly: (CountedPaletteMusic.Empty, {}, 0),
    CountedPaletteMusic.OutdoorMode.rolling: (CountedPaletteMusic.Direction, {'direction': CountedPaletteMusic.Rotation}, 1),
}
