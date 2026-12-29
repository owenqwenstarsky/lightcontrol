# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import selectors
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class StandardStatus(ReadWriteKaitaiStruct):
    """Reply bodies for the standard status domains. Read-only, so there is no writer.
    Each SKU schema declares which domains its reply frame accepts.
    """

    class ColourMode(IntEnum):
        video = 0
        legacy_static = 2
        single_music = 3
        scene = 4
        diy = 10
        early_static = 11
        early_music = 12
        whole_static = 13
        styled_music = 14
        rhythm_flag_music = 15
        masked_music = 17
        music = 19
        big_endian_static = 20
        static = 21
        music_indicator = 22
        scene_groups = 71

    class Domain(IntEnum):
        power = 1
        brightness = 4
        colour_mode = 5
        firmware = 6
        hardware = 7
        current_limit = 14
        configured_strings = 15
        gradual_early = 20
        wifi_hardware = 32
        wifi_firmware = 33
        strip_direction = 48
        camera_position = 49
        camera_status = 50
        parts = 51
        indexed_parts = 54
        curtain_direction = 57
        physical_ic_count = 64
        power_on_behaviour = 65
        source_parts = 66
        dreamview_members = 67
        brightness_mode = 69
        scene_groups = 72
        dreamview_brightness = 80
        dreamview_saturation = 81
        dreamview_sample = 82
        dreamview_sound = 83
        dreamview = 84
        dreamview_module = 96
        preset_count = 114
        preset_colours = 115
        preset_scenes = 116
        lamp_presets = 123
        colour_segments = 162
        gradual = 163
        segments = 165
        logo = 166
        display_setting = 169
        relative_brightness = 174
        low_blue_light = 186
        protocol_id = 239
    def __init__(self, _io=None, _parent=None, _root=None):
        super(StandardStatus, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(StandardStatus, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class BarMusicReply(ReadWriteKaitaiStruct):
        """Uploaded modes 73, 80, 81 and 82 report only the mode and sensitivity.  The others report a colour for each bar."""
        def __init__(self, early, _io=None, _parent=None, _root=None):
            super(StandardStatus.BarMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.early = early

        def _read(self):
            self.mode_id = self._io.read_u1()
            self.raw_sensitivity = self._io.read_u1()
            if  ((self.mode_id == 3) or ( ((self.early) and (self.mode_id == 5)) )) :
                pass
                self.style = self._io.read_u1()

            if (not (self.uploaded)):
                pass
                self.has_fixed_colour = self._io.read_u1()

            if (not (self.uploaded)):
                pass
                self.bar_colours = []
                for i in range(2):
                    _t_bar_colours = shared_values.SharedValues.Rgb(self._io)
                    try:
                        _t_bar_colours._read()
                    finally:
                        self.bar_colours.append(_t_bar_colours)


            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if  ((self.mode_id == 3) or ( ((self.early) and (self.mode_id == 5)) )) :
                pass

            if (not (self.uploaded)):
                pass

            if (not (self.uploaded)):
                pass
                for i in range(len(self.bar_colours)):
                    pass
                    self.bar_colours[i]._fetch_instances()




        def _write__seq(self, io=None):
            super(StandardStatus.BarMusicReply, self)._write__seq(io)
            self._io.write_u1(self.mode_id)
            self._io.write_u1(self.raw_sensitivity)
            if  ((self.mode_id == 3) or ( ((self.early) and (self.mode_id == 5)) )) :
                pass
                self._io.write_u1(self.style)

            if (not (self.uploaded)):
                pass
                self._io.write_u1(self.has_fixed_colour)

            if (not (self.uploaded)):
                pass
                for i in range(len(self.bar_colours)):
                    pass
                    self.bar_colours[i]._write__seq(self._io)


            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if  ((self.mode_id == 3) or ( ((self.early) and (self.mode_id == 5)) )) :
                pass

            if (not (self.uploaded)):
                pass

            if (not (self.uploaded)):
                pass
                if len(self.bar_colours) != 2:
                    raise kaitaistruct.ConsistencyError(u"bar_colours", 2, len(self.bar_colours))
                for i in range(len(self.bar_colours)):
                    pass


            self._dirty = False

        @property
        def sensitivity(self):
            if hasattr(self, '_m_sensitivity'):
                return self._m_sensitivity

            self._m_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)
            return getattr(self, '_m_sensitivity', None)

        def _invalidate_sensitivity(self):
            del self._m_sensitivity
        @property
        def uploaded(self):
            if hasattr(self, '_m_uploaded'):
                return self._m_uploaded

            self._m_uploaded =  ((self.mode_id == 73) or ( ((self.mode_id >= 80) and (self.mode_id <= 82)) )) 
            return getattr(self, '_m_uploaded', None)

        def _invalidate_uploaded(self):
            del self._m_uploaded

    class FixedMusicColour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.FixedMusicColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.enabled = self._io.read_u1()
            if self.enabled != 0:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.enabled != 0:
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.FixedMusicColour, self)._write__seq(io)
            self._io.write_u1(self.enabled)
            if self.enabled != 0:
                pass
                self.rgb._write__seq(self._io)



        def _check(self):
            if self.enabled != 0:
                pass

            self._dirty = False


    class FlaggedReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.FlaggedReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb = shared_values.SharedValues.Rgb(self._io)
            self.rgb._read()
            self.kelvin_flag = self._io.read_u1()
            self.companion = shared_values.SharedValues.Rgb(self._io)
            self.companion._read()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb._fetch_instances()
            self.companion._fetch_instances()


        def _write__seq(self, io=None):
            super(StandardStatus.FlaggedReply, self)._write__seq(io)
            self.rgb._write__seq(self._io)
            self._io.write_u1(self.kelvin_flag)
            self.companion._write__seq(self._io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def is_kelvin(self):
            if hasattr(self, '_m_is_kelvin'):
                return self._m_is_kelvin

            self._m_is_kelvin = self.kelvin_flag == 1
            return getattr(self, '_m_is_kelvin', None)

        def _invalidate_is_kelvin(self):
            del self._m_is_kelvin

    class FloorMusicColour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.FloorMusicColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.has_fixed_colour = self._io.read_u1()
            if self.has_fixed_colour != 0:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_fixed_colour != 0:
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.FloorMusicColour, self)._write__seq(io)
            self._io.write_u1(self.has_fixed_colour)
            if self.has_fixed_colour != 0:
                pass
                self.rgb._write__seq(self._io)



        def _check(self):
            if self.has_fixed_colour != 0:
                pass

            self._dirty = False


    class FloorMusicReply(ReadWriteKaitaiStruct):
        """Older standalone readers take a colour flag even on codes that later readers treat as uploaded."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.FloorMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._should_write_legacy_colour = False
            self.legacy_colour__enabled = True

        def _read(self):
            if (not (self._io.is_eof())):
                pass
                self.mode_id = KaitaiStream.resolve_enum(selectors.Selectors.RhythmFlagMusicMode, self._io.read_u1())

            if (not (self._io.is_eof())):
                pass
                self.raw_sensitivity = self._io.read_u1()

            if  (((not (self._io.is_eof()))) and (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.rhythm)) :
                pass
                self.style = self._io.read_u1()

            if  (((not (self._io.is_eof()))) and ((not (self.uploaded)))) :
                pass
                self.has_fixed_colour = self._io.read_u1()

            if  ((self._io.size() - self._io.pos() >= 3) and ((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if (not (self._io.is_eof())):
                pass

            if (not (self._io.is_eof())):
                pass

            if  (((not (self._io.is_eof()))) and (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.rhythm)) :
                pass

            if  (((not (self._io.is_eof()))) and ((not (self.uploaded)))) :
                pass

            if  ((self._io.size() - self._io.pos() >= 3) and ((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()

            _ = self.legacy_colour
            if hasattr(self, '_m_legacy_colour'):
                pass
                self._m_legacy_colour._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.FloorMusicReply, self)._write__seq(io)
            self._should_write_legacy_colour = self.legacy_colour__enabled
            if (not (self._io.is_eof())):
                pass
                self._io.write_u1(int(self.mode_id))

            if (not (self._io.is_eof())):
                pass
                self._io.write_u1(self.raw_sensitivity)

            if  (((not (self._io.is_eof()))) and (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.rhythm)) :
                pass
                self._io.write_u1(self.style)

            if  (((not (self._io.is_eof()))) and ((not (self.uploaded)))) :
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  ((self._io.size() - self._io.pos() >= 3) and ((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.legacy_colour__enabled:
                pass

            self._dirty = False

        @property
        def legacy_colour(self):
            if self._should_write_legacy_colour:
                self._write_legacy_colour()
            if hasattr(self, '_m_legacy_colour'):
                return self._m_legacy_colour

            if not self.legacy_colour__enabled:
                return None

            if  ((self.uploaded) and (self._io.size() >= 6)) :
                pass
                _pos = self._io.pos()
                self._io.seek(2)
                self._m_legacy_colour = StandardStatus.FloorMusicColour(self._io, self, self._root)
                self._m_legacy_colour._read()
                self._io.seek(_pos)

            return getattr(self, '_m_legacy_colour', None)

        @legacy_colour.setter
        def legacy_colour(self, v):
            self._dirty = True
            self._m_legacy_colour = v

        def _write_legacy_colour(self):
            self._should_write_legacy_colour = False
            if  ((self.uploaded) and (self._io.size() >= 6)) :
                pass
                _pos = self._io.pos()
                self._io.seek(2)
                if self._m_legacy_colour._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"legacy_colour", self._root, self._m_legacy_colour._root)
                if self._m_legacy_colour._parent != self:
                    raise kaitaistruct.ConsistencyError(u"legacy_colour", self, self._m_legacy_colour._parent)
                self._m_legacy_colour._write__seq(self._io)
                self._io.seek(_pos)


        @property
        def sensitivity(self):
            if hasattr(self, '_m_sensitivity'):
                return self._m_sensitivity

            if self._io.size() >= 2:
                pass
                self._m_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)

            return getattr(self, '_m_sensitivity', None)

        def _invalidate_sensitivity(self):
            del self._m_sensitivity
        @property
        def uploaded(self):
            if hasattr(self, '_m_uploaded'):
                return self._m_uploaded

            self._m_uploaded =  ((self.mode_id == selectors.Selectors.RhythmFlagMusicMode.separation) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.skittles) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.candy_crush) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.fusion) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.torch) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.shiny)) 
            return getattr(self, '_m_uploaded', None)

        def _invalidate_uploaded(self):
            del self._m_uploaded

    class OutdoorMusicReply(ReadWriteKaitaiStruct):
        """Only spectrum includes a style. Combined reports can stop after the programme or sensitivity."""
        def __init__(self, permanent, _io=None, _parent=None, _root=None):
            super(StandardStatus.OutdoorMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.permanent = permanent

        def _read(self):
            self.mode_id = self._io.read_u1()
            if (not (self._io.is_eof())):
                pass
                self.raw_sensitivity = self._io.read_u1()

            if  ((self.mode_id == 4) and ((not (self._io.is_eof())))) :
                pass
                self.style = self._io.read_u1()

            if  (((not (self.uploaded))) and ((not (self._io.is_eof())))) :
                pass
                self.has_fixed_colour = self._io.read_u1()

            if  (((not (self.uploaded))) and (self._io.size() - self._io.pos() >= 3) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if (not (self._io.is_eof())):
                pass

            if  ((self.mode_id == 4) and ((not (self._io.is_eof())))) :
                pass

            if  (((not (self.uploaded))) and ((not (self._io.is_eof())))) :
                pass

            if  (((not (self.uploaded))) and (self._io.size() - self._io.pos() >= 3) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.OutdoorMusicReply, self)._write__seq(io)
            self._io.write_u1(self.mode_id)
            if (not (self._io.is_eof())):
                pass
                self._io.write_u1(self.raw_sensitivity)

            if  ((self.mode_id == 4) and ((not (self._io.is_eof())))) :
                pass
                self._io.write_u1(self.style)

            if  (((not (self.uploaded))) and ((not (self._io.is_eof())))) :
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  (((not (self.uploaded))) and (self._io.size() - self._io.pos() >= 3) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def sensitivity(self):
            if hasattr(self, '_m_sensitivity'):
                return self._m_sensitivity

            if self._io.size() >= 2:
                pass
                self._m_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)

            return getattr(self, '_m_sensitivity', None)

        def _invalidate_sensitivity(self):
            del self._m_sensitivity
        @property
        def uploaded(self):
            if hasattr(self, '_m_uploaded'):
                return self._m_uploaded

            self._m_uploaded =  ((self.permanent) and ( ((self.mode_id == 49) or (self.mode_id == 71) or (self.mode_id == 72) or (self.mode_id == 81) or (self.mode_id == 113)) )) 
            return getattr(self, '_m_uploaded', None)

        def _invalidate_uploaded(self):
            del self._m_uploaded

    class PanelMusicReply(ReadWriteKaitaiStruct):
        """Reply style belongs to selector 4, not the selector used for styled writes."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.PanelMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(selectors.Selectors.MusicMode, self._io.read_u1())
            self.raw_sensitivity = self._io.read_u1()
            if self.mode_id == selectors.Selectors.MusicMode.spectrum:
                pass
                self.style = self._io.read_u1()

            if self.has_colour_flag:
                pass
                self.has_fixed_colour = self._io.read_u1()

            if  ((self.has_colour_flag) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.mode_id == selectors.Selectors.MusicMode.spectrum:
                pass

            if self.has_colour_flag:
                pass

            if  ((self.has_colour_flag) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.PanelMusicReply, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.raw_sensitivity)
            if self.mode_id == selectors.Selectors.MusicMode.spectrum:
                pass
                self._io.write_u1(self.style)

            if self.has_colour_flag:
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  ((self.has_colour_flag) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.mode_id == selectors.Selectors.MusicMode.spectrum:
                pass

            if self.has_colour_flag:
                pass

            if  ((self.has_colour_flag) and (self.has_fixed_colour != 0)) :
                pass

            self._dirty = False

        @property
        def has_colour_flag(self):
            if hasattr(self, '_m_has_colour_flag'):
                return self._m_has_colour_flag

            self._m_has_colour_flag =  ((self.mode_id != selectors.Selectors.MusicMode.separation) and (self.mode_id != selectors.Selectors.MusicMode.skittles) and (self.mode_id != selectors.Selectors.MusicMode.candy_crush) and (self.mode_id != selectors.Selectors.MusicMode.fusion) and (self.mode_id != selectors.Selectors.MusicMode.torch) and (self.mode_id != selectors.Selectors.MusicMode.shiny_palette)) 
            return getattr(self, '_m_has_colour_flag', None)

        def _invalidate_has_colour_flag(self):
            del self._m_has_colour_flag
        @property
        def sensitivity(self):
            if hasattr(self, '_m_sensitivity'):
                return self._m_sensitivity

            self._m_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)
            return getattr(self, '_m_sensitivity', None)

        def _invalidate_sensitivity(self):
            del self._m_sensitivity

    class PlainMusicReply(ReadWriteKaitaiStruct):
        """Codes 1 and 2 carry a colour.  Nothing reports whether the others use one."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.PlainMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = self._io.read_u1()
            self.raw_sensitivity = self._io.read_u1()
            if self.has_rgb:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_rgb:
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.PlainMusicReply, self)._write__seq(io)
            self._io.write_u1(self.mode_id)
            self._io.write_u1(self.raw_sensitivity)
            if self.has_rgb:
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.has_rgb:
                pass

            self._dirty = False

        @property
        def has_rgb(self):
            if hasattr(self, '_m_has_rgb'):
                return self._m_has_rgb

            self._m_has_rgb =  ((self.mode_id == 1) or (self.mode_id == 2)) 
            return getattr(self, '_m_has_rgb', None)

        def _invalidate_has_rgb(self):
            del self._m_has_rgb
        @property
        def sensitivity(self):
            if hasattr(self, '_m_sensitivity'):
                return self._m_sensitivity

            self._m_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)
            return getattr(self, '_m_sensitivity', None)

        def _invalidate_sensitivity(self):
            del self._m_sensitivity

    class RelativeBrightnessReply(ReadWriteKaitaiStruct):
        """Four visible edges and two retained slots, regardless of the reported count."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.RelativeBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(1)
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, self._io, u"/types/relative_brightness_reply/seq/0")
            self.reported_count = self._io.read_u1()
            self.edges = []
            for i in range(4):
                self.edges.append(self._io.read_s1())

            self.retained_edge_pair = self._io.read_bytes(2)
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.edges)):
                pass



        def _write__seq(self, io=None):
            super(StandardStatus.RelativeBrightnessReply, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            self._io.write_u1(self.reported_count)
            for i in range(len(self.edges)):
                pass
                self._io.write_s1(self.edges[i])

            self._io.write_bytes(self.retained_edge_pair)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.selector) != 1:
                raise kaitaistruct.ConsistencyError(u"selector", 1, len(self.selector))
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, None, u"/types/relative_brightness_reply/seq/0")
            if len(self.edges) != 4:
                raise kaitaistruct.ConsistencyError(u"edges", 4, len(self.edges))
            for i in range(len(self.edges)):
                pass

            if len(self.retained_edge_pair) != 2:
                raise kaitaistruct.ConsistencyError(u"retained_edge_pair", 2, len(self.retained_edge_pair))
            self._dirty = False

        @property
        def num_edges(self):
            if hasattr(self, '_m_num_edges'):
                return self._m_num_edges

            self._m_num_edges = (6 if self.reported_count == 6 else 4)
            return getattr(self, '_m_num_edges', None)

        def _invalidate_num_edges(self):
            del self._m_num_edges

    class RgbMode(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.RgbMode, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_u1()
            if not  ((self.selector == 2) or (self.selector == 3) or (self.selector == 4) or (self.selector == 10) or (self.selector == 11) or (self.selector == 12) or (self.selector == 13) or (self.selector == 14) or (self.selector == 17) or (self.selector == 19) or (self.selector == 20) or (self.selector == 21)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, self._io, u"/types/rgb_mode/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(StandardStatus.RgbMode, self)._write__seq(io)
            self._io.write_u1(self.selector)


        def _check(self):
            if not  ((self.selector == 2) or (self.selector == 3) or (self.selector == 4) or (self.selector == 10) or (self.selector == 11) or (self.selector == 12) or (self.selector == 13) or (self.selector == 14) or (self.selector == 17) or (self.selector == 19) or (self.selector == 20) or (self.selector == 21)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, None, u"/types/rgb_mode/seq/0")
            self._dirty = False

        @property
        def colour_only(self):
            if hasattr(self, '_m_colour_only'):
                return self._m_colour_only

            self._m_colour_only = self.selector == 11
            return getattr(self, '_m_colour_only', None)

        def _invalidate_colour_only(self):
            del self._m_colour_only
        @property
        def mode(self):
            if hasattr(self, '_m_mode'):
                return self._m_mode

            self._m_mode = (StandardStatus.ColourMode.whole_static if  ((self.selector == 2) or (self.selector == 11) or (self.selector == 13) or (self.selector == 21))  else (StandardStatus.ColourMode.big_endian_static if self.selector == 20 else (StandardStatus.ColourMode.scene if self.selector == 4 else (StandardStatus.ColourMode.diy if self.selector == 10 else StandardStatus.ColourMode.music))))
            return getattr(self, '_m_mode', None)

        def _invalidate_mode(self):
            del self._m_mode

    class RgbMusicReply(ReadWriteKaitaiStruct):
        """The controller, not the selector, determines the meaning of the first byte and the colour offset."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.RgbMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._should_write_picker = False
            self.picker__enabled = True
            self._should_write_single_rgb = False
            self.single_rgb__enabled = True
            self._should_write_style = False
            self.style__enabled = True
            self._should_write_styled = False
            self.styled__enabled = True

        def _read(self):
            self.code_or_flag = self._io.read_u1()
            self.sensitivity = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _ = self.picker
            if hasattr(self, '_m_picker'):
                pass
                self._m_picker._fetch_instances()

            _ = self.single_rgb
            if hasattr(self, '_m_single_rgb'):
                pass
                self._m_single_rgb._fetch_instances()

            _ = self.style
            if hasattr(self, '_m_style'):
                pass

            _ = self.styled
            if hasattr(self, '_m_styled'):
                pass
                self._m_styled._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.RgbMusicReply, self)._write__seq(io)
            self._should_write_picker = self.picker__enabled
            self._should_write_single_rgb = self.single_rgb__enabled
            self._should_write_style = self.style__enabled
            self._should_write_styled = self.styled__enabled
            self._io.write_u1(self.code_or_flag)
            self._io.write_u1(self.sensitivity)


        def _check(self):
            if self.picker__enabled:
                pass
                if self._m_picker._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"picker", self._root, self._m_picker._root)
                if self._m_picker._parent != self:
                    raise kaitaistruct.ConsistencyError(u"picker", self, self._m_picker._parent)

            if self.single_rgb__enabled:
                pass
                if self.code_or_flag != 0:
                    pass


            if self.style__enabled:
                pass

            if self.styled__enabled:
                pass
                if self._m_styled._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"styled", self._root, self._m_styled._root)
                if self._m_styled._parent != self:
                    raise kaitaistruct.ConsistencyError(u"styled", self, self._m_styled._parent)

            self._dirty = False

        @property
        def picker(self):
            if self._should_write_picker:
                self._write_picker()
            if hasattr(self, '_m_picker'):
                return self._m_picker

            if not self.picker__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(3)
            self._m_picker = StandardStatus.FixedMusicColour(self._io, self, self._root)
            self._m_picker._read()
            self._io.seek(_pos)
            return getattr(self, '_m_picker', None)

        @picker.setter
        def picker(self, v):
            self._dirty = True
            self._m_picker = v

        def _write_picker(self):
            self._should_write_picker = False
            _pos = self._io.pos()
            self._io.seek(3)
            self._m_picker._write__seq(self._io)
            self._io.seek(_pos)

        @property
        def single_rgb(self):
            if self._should_write_single_rgb:
                self._write_single_rgb()
            if hasattr(self, '_m_single_rgb'):
                return self._m_single_rgb

            if not self.single_rgb__enabled:
                return None

            if self.code_or_flag != 0:
                pass
                _pos = self._io.pos()
                self._io.seek(2)
                self._m_single_rgb = shared_values.SharedValues.Rgb(self._io)
                self._m_single_rgb._read()
                self._io.seek(_pos)

            return getattr(self, '_m_single_rgb', None)

        @single_rgb.setter
        def single_rgb(self, v):
            self._dirty = True
            self._m_single_rgb = v

        def _write_single_rgb(self):
            self._should_write_single_rgb = False
            if self.code_or_flag != 0:
                pass
                _pos = self._io.pos()
                self._io.seek(2)
                self._m_single_rgb._write__seq(self._io)
                self._io.seek(_pos)


        @property
        def style(self):
            if self._should_write_style:
                self._write_style()
            if hasattr(self, '_m_style'):
                return self._m_style

            if not self.style__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(2)
            self._m_style = self._io.read_u1()
            self._io.seek(_pos)
            return getattr(self, '_m_style', None)

        @style.setter
        def style(self, v):
            self._dirty = True
            self._m_style = v

        def _write_style(self):
            self._should_write_style = False
            _pos = self._io.pos()
            self._io.seek(2)
            self._io.write_u1(self._m_style)
            self._io.seek(_pos)

        @property
        def styled(self):
            if self._should_write_styled:
                self._write_styled()
            if hasattr(self, '_m_styled'):
                return self._m_styled

            if not self.styled__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(2)
            self._m_styled = StandardStatus.FixedMusicColour(self._io, self, self._root)
            self._m_styled._read()
            self._io.seek(_pos)
            return getattr(self, '_m_styled', None)

        @styled.setter
        def styled(self, v):
            self._dirty = True
            self._m_styled = v

        def _write_styled(self):
            self._should_write_styled = False
            _pos = self._io.pos()
            self._io.seek(2)
            self._m_styled._write__seq(self._io)
            self._io.seek(_pos)


    class SelectableColourReply(ReadWriteKaitaiStruct):
        """The resolved controller selects the layout, not the mode tag."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.SelectableColourReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._should_write_flagged = False
            self.flagged__enabled = True
            self._should_write_signed_kelvin = False
            self.signed_kelvin__enabled = True

        def _read(self):
            pass
            self._dirty = False


        def _fetch_instances(self):
            pass
            _ = self.flagged
            if hasattr(self, '_m_flagged'):
                pass
                self._m_flagged._fetch_instances()

            _ = self.signed_kelvin
            if hasattr(self, '_m_signed_kelvin'):
                pass
                self._m_signed_kelvin._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.SelectableColourReply, self)._write__seq(io)
            self._should_write_flagged = self.flagged__enabled
            self._should_write_signed_kelvin = self.signed_kelvin__enabled


        def _check(self):
            if self.flagged__enabled:
                pass
                if self._m_flagged._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"flagged", self._root, self._m_flagged._root)
                if self._m_flagged._parent != self:
                    raise kaitaistruct.ConsistencyError(u"flagged", self, self._m_flagged._parent)

            if self.signed_kelvin__enabled:
                pass
                if self._m_signed_kelvin._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"signed_kelvin", self._root, self._m_signed_kelvin._root)
                if self._m_signed_kelvin._parent != self:
                    raise kaitaistruct.ConsistencyError(u"signed_kelvin", self, self._m_signed_kelvin._parent)

            self._dirty = False

        @property
        def flagged(self):
            if self._should_write_flagged:
                self._write_flagged()
            if hasattr(self, '_m_flagged'):
                return self._m_flagged

            if not self.flagged__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(0)
            self._m_flagged = StandardStatus.FlaggedReply(self._io, self, self._root)
            self._m_flagged._read()
            self._io.seek(_pos)
            return getattr(self, '_m_flagged', None)

        @flagged.setter
        def flagged(self, v):
            self._dirty = True
            self._m_flagged = v

        def _write_flagged(self):
            self._should_write_flagged = False
            _pos = self._io.pos()
            self._io.seek(0)
            self._m_flagged._write__seq(self._io)
            self._io.seek(_pos)

        @property
        def signed_kelvin(self):
            if self._should_write_signed_kelvin:
                self._write_signed_kelvin()
            if hasattr(self, '_m_signed_kelvin'):
                return self._m_signed_kelvin

            if not self.signed_kelvin__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(0)
            self._m_signed_kelvin = StandardStatus.SignedKelvinReply(self._io, self, self._root)
            self._m_signed_kelvin._read()
            self._io.seek(_pos)
            return getattr(self, '_m_signed_kelvin', None)

        @signed_kelvin.setter
        def signed_kelvin(self, v):
            self._dirty = True
            self._m_signed_kelvin = v

        def _write_signed_kelvin(self):
            self._should_write_signed_kelvin = False
            _pos = self._io.pos()
            self._io.seek(0)
            self._m_signed_kelvin._write__seq(self._io)
            self._io.seek(_pos)


    class ShortMusicReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.ShortMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = self._io.read_u1()
            self.raw_sensitivity = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(StandardStatus.ShortMusicReply, self)._write__seq(io)
            self._io.write_u1(self.mode_id)
            self._io.write_u1(self.raw_sensitivity)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def reported_sensitivity(self):
            if hasattr(self, '_m_reported_sensitivity'):
                return self._m_reported_sensitivity

            self._m_reported_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)
            return getattr(self, '_m_reported_sensitivity', None)

        def _invalidate_reported_sensitivity(self):
            del self._m_reported_sensitivity

    class SignedKelvinReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.SignedKelvinReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb = shared_values.SharedValues.Rgb(self._io)
            self.rgb._read()
            self.kelvin = self._io.read_s2be()
            self.companion = shared_values.SharedValues.Rgb(self._io)
            self.companion._read()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb._fetch_instances()
            self.companion._fetch_instances()


        def _write__seq(self, io=None):
            super(StandardStatus.SignedKelvinReply, self)._write__seq(io)
            self.rgb._write__seq(self._io)
            self._io.write_s2be(self.kelvin)
            self.companion._write__seq(self._io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StaticIndicator(ReadWriteKaitaiStruct):
        """The mode is static but the reply does not supply a colour."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.StaticIndicator, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(StandardStatus.StaticIndicator, self)._write__seq(io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StripMusicReply(ReadWriteKaitaiStruct):
        """Early mode codes 16, 18 and 19 carry no style. Uploaded modes start at 48 and report only the mode and sensitivity.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.StripMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = self._io.read_u1()
            self.raw_sensitivity = self._io.read_u1()
            if  (((not (self.uploaded))) and (self.mode_id != 16) and (self.mode_id != 18) and (self.mode_id != 19)) :
                pass
                self.style = self._io.read_u1()

            if (not (self.uploaded)):
                pass
                self.has_fixed_colour = self._io.read_u1()

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if  (((not (self.uploaded))) and (self.mode_id != 16) and (self.mode_id != 18) and (self.mode_id != 19)) :
                pass

            if (not (self.uploaded)):
                pass

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.StripMusicReply, self)._write__seq(io)
            self._io.write_u1(self.mode_id)
            self._io.write_u1(self.raw_sensitivity)
            if  (((not (self.uploaded))) and (self.mode_id != 16) and (self.mode_id != 18) and (self.mode_id != 19)) :
                pass
                self._io.write_u1(self.style)

            if (not (self.uploaded)):
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if  (((not (self.uploaded))) and (self.mode_id != 16) and (self.mode_id != 18) and (self.mode_id != 19)) :
                pass

            if (not (self.uploaded)):
                pass

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass

            self._dirty = False

        @property
        def sensitivity(self):
            if hasattr(self, '_m_sensitivity'):
                return self._m_sensitivity

            self._m_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)
            return getattr(self, '_m_sensitivity', None)

        def _invalidate_sensitivity(self):
            del self._m_sensitivity
        @property
        def uploaded(self):
            if hasattr(self, '_m_uploaded'):
                return self._m_uploaded

            self._m_uploaded = self.mode_id >= 48
            return getattr(self, '_m_uploaded', None)

        def _invalidate_uploaded(self):
            del self._m_uploaded

    class StripStaticReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(StandardStatus.StripStaticReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.gradual = self._io.read_u1()
            self.kelvin = self._io.read_s2be()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(StandardStatus.StripStaticReply, self)._write__seq(io)
            self._io.write_u1(self.gradual)
            self._io.write_s2be(self.kelvin)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StyledMusicReply(ReadWriteKaitaiStruct):
        def __init__(self, short_uploads, _io=None, _parent=None, _root=None):
            super(StandardStatus.StyledMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.short_uploads = short_uploads

        def _read(self):
            self.mode_id = self._io.read_u1()
            self.raw_sensitivity = self._io.read_u1()
            if (not (self.uploaded)):
                pass
                self.style = self._io.read_u1()

            if (not (self.uploaded)):
                pass
                self.has_fixed_colour = self._io.read_u1()

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if (not (self.uploaded)):
                pass

            if (not (self.uploaded)):
                pass

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(StandardStatus.StyledMusicReply, self)._write__seq(io)
            self._io.write_u1(self.mode_id)
            self._io.write_u1(self.raw_sensitivity)
            if (not (self.uploaded)):
                pass
                self._io.write_u1(self.style)

            if (not (self.uploaded)):
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if (not (self.uploaded)):
                pass

            if (not (self.uploaded)):
                pass

            if  (((not (self.uploaded))) and (self.has_fixed_colour != 0)) :
                pass

            self._dirty = False

        @property
        def sensitivity(self):
            if hasattr(self, '_m_sensitivity'):
                return self._m_sensitivity

            self._m_sensitivity = (99 if self.raw_sensitivity > 99 else self.raw_sensitivity)
            return getattr(self, '_m_sensitivity', None)

        def _invalidate_sensitivity(self):
            del self._m_sensitivity
        @property
        def uploaded(self):
            if hasattr(self, '_m_uploaded'):
                return self._m_uploaded

            self._m_uploaded =  ((self.short_uploads) and (self.mode_id >= 48) and (self.mode_id <= 55)) 
            return getattr(self, '_m_uploaded', None)

        def _invalidate_uploaded(self):
            del self._m_uploaded



StandardStatus.RelativeBrightnessReply.selector = b'\x01'
