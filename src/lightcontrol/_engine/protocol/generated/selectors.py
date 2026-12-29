# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Selectors(ReadWriteKaitaiStruct):
    """Mode selectors carried inside a command frame. Importing this block grants
    nothing; each SKU schema decides which selectors its command frame accepts.
    """

    class CaptureRegion(IntEnum):
        part = 8
        all = 9

    class MusicMode(IntEnum):
        dynamic = 0
        soft = 1
        rhythm = 3
        spectrum = 4
        energetic = 5
        rolling = 6
        piano_keys_alternate = 7
        impact = 8
        spray = 9
        bloom = 48
        shiny = 49
        separation = 50
        hopping = 51
        piano_keys = 52
        fountain = 53
        day_and_night = 55
        beat_palette = 73
        skittles = 77
        candy_crush = 78
        fusion = 79
        torch = 80
        shiny_palette = 81
        glitter_palette = 82
        sprawl = 124
        graffiti = 125
        palette_84 = 132
        palette_85 = 133
        palette_92 = 146
        byte_indexed_palette = 163

    class RhythmFlagMusicMode(IntEnum):
        energetic = 0
        hopping = 2
        rhythm = 4
        beat = 6
        spray = 7
        bounce = 8
        separation = 50
        skittles = 77
        candy_crush = 78
        fusion = 79
        torch = 80
        shiny = 81

    class VideoSource(IntEnum):
        movie = 0
        game = 1
    def __init__(self, _io=None, _parent=None, _root=None):
        super(Selectors, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(Selectors, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class DiySelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Selectors.DiySelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Selectors.DiySelector, self)._write__seq(io)
            self._io.write_u2le(self.code)


        def _check(self):
            self._dirty = False


    class MusicSelector(ReadWriteKaitaiStruct):
        """Modes with an uploaded body report only the mode and sensitivity. The others add a style, and a colour when the fixed-colour flag is not zero.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Selectors.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(Selectors.MusicMode, self._io.read_u1())
            self.sensitivity = self._io.read_u1()
            if self.has_inline_style:
                pass
                self.style = self._io.read_u1()

            if self.has_inline_style:
                pass
                self.has_fixed_colour = self._io.read_u1()

            if  ((self.has_inline_style) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_inline_style:
                pass

            if self.has_inline_style:
                pass

            if  ((self.has_inline_style) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(Selectors.MusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.sensitivity)
            if self.has_inline_style:
                pass
                self._io.write_u1(self.style)

            if self.has_inline_style:
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  ((self.has_inline_style) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._write__seq(self._io)



        def _check(self):
            if self.has_inline_style:
                pass

            if self.has_inline_style:
                pass

            if  ((self.has_inline_style) and (self.has_fixed_colour != 0)) :
                pass

            self._dirty = False

        @property
        def has_inline_style(self):
            if hasattr(self, '_m_has_inline_style'):
                return self._m_has_inline_style

            self._m_has_inline_style =  ((self.mode_id == Selectors.MusicMode.rhythm) or (self.mode_id == Selectors.MusicMode.spectrum) or (self.mode_id == Selectors.MusicMode.energetic) or (self.mode_id == Selectors.MusicMode.rolling) or (self.mode_id == Selectors.MusicMode.dynamic) or (self.mode_id == Selectors.MusicMode.soft)) 
            return getattr(self, '_m_has_inline_style', None)

        def _invalidate_has_inline_style(self):
            del self._m_has_inline_style

    class PictureCaptureVideoSelector(ReadWriteKaitaiStruct):
        """Picture then capture region, with an uninterpreted fixed byte before softness; no brightness field."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Selectors.PictureCaptureVideoSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.source = KaitaiStream.resolve_enum(Selectors.VideoSource, self._io.read_u1())
            if not  ((self.source == Selectors.VideoSource.movie) or (self.source == Selectors.VideoSource.game)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.source, self._io, u"/types/picture_capture_video_selector/seq/0")
            self.capture_region = KaitaiStream.resolve_enum(Selectors.CaptureRegion, self._io.read_u1())
            if not isinstance(self.capture_region, Selectors.CaptureRegion):
                raise kaitaistruct.ValidationNotInEnumError(self.capture_region, self._io, u"/types/picture_capture_video_selector/seq/1")
            self.saturation = self._io.read_u1()
            if not self.saturation >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.saturation, self._io, u"/types/picture_capture_video_selector/seq/2")
            if not self.saturation <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.saturation, self._io, u"/types/picture_capture_video_selector/seq/2")
            self.sound_effects = self._io.read_u1()
            if not self.sound_effects <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.sound_effects, self._io, u"/types/picture_capture_video_selector/seq/3")
            self.unknown_fixed = self._io.read_bytes(1)
            if not self.unknown_fixed == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.unknown_fixed, self._io, u"/types/picture_capture_video_selector/seq/4")
            self.softness = self._io.read_u1()
            if not self.softness >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.softness, self._io, u"/types/picture_capture_video_selector/seq/5")
            if not self.softness <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.softness, self._io, u"/types/picture_capture_video_selector/seq/5")
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Selectors.PictureCaptureVideoSelector, self)._write__seq(io)
            self._io.write_u1(int(self.source))
            self._io.write_u1(int(self.capture_region))
            self._io.write_u1(self.saturation)
            self._io.write_u1(self.sound_effects)
            self._io.write_bytes(self.unknown_fixed)
            self._io.write_u1(self.softness)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.source == Selectors.VideoSource.movie) or (self.source == Selectors.VideoSource.game)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.source, None, u"/types/picture_capture_video_selector/seq/0")
            if not isinstance(self.capture_region, Selectors.CaptureRegion):
                raise kaitaistruct.ValidationNotInEnumError(self.capture_region, None, u"/types/picture_capture_video_selector/seq/1")
            if not self.saturation >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.saturation, None, u"/types/picture_capture_video_selector/seq/2")
            if not self.saturation <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.saturation, None, u"/types/picture_capture_video_selector/seq/2")
            if not self.sound_effects <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.sound_effects, None, u"/types/picture_capture_video_selector/seq/3")
            if len(self.unknown_fixed) != 1:
                raise kaitaistruct.ConsistencyError(u"unknown_fixed", 1, len(self.unknown_fixed))
            if not self.unknown_fixed == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.unknown_fixed, None, u"/types/picture_capture_video_selector/seq/4")
            if not self.softness >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.softness, None, u"/types/picture_capture_video_selector/seq/5")
            if not self.softness <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.softness, None, u"/types/picture_capture_video_selector/seq/5")
            self._dirty = False


    class RhythmFlagMusicSelector(ReadWriteKaitaiStruct):
        """Music selector carried under sub-command 0x0f. Inline modes carry their fixed-colour flag and optional RGB inline (rhythm also carries a leading dynamic flag: 1 dynamic, 0 calm); companion-backed modes carry only mode and sensitivity.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Selectors.RhythmFlagMusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(Selectors.RhythmFlagMusicMode, self._io.read_u1())
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/rhythm_flag_music_selector/seq/1")
            if self.mode_id == Selectors.RhythmFlagMusicMode.rhythm:
                pass
                self.dynamic = self._io.read_u1()
                if not self.dynamic <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.dynamic, self._io, u"/types/rhythm_flag_music_selector/seq/2")

            if self.has_inline_colour:
                pass
                self.has_fixed_colour = self._io.read_u1()
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, self._io, u"/types/rhythm_flag_music_selector/seq/3")

            if  ((self.has_inline_colour) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.mode_id == Selectors.RhythmFlagMusicMode.rhythm:
                pass

            if self.has_inline_colour:
                pass

            if  ((self.has_inline_colour) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(Selectors.RhythmFlagMusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.sensitivity)
            if self.mode_id == Selectors.RhythmFlagMusicMode.rhythm:
                pass
                self._io.write_u1(self.dynamic)

            if self.has_inline_colour:
                pass
                self._io.write_u1(self.has_fixed_colour)

            if  ((self.has_inline_colour) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._write__seq(self._io)



        def _check(self):
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/rhythm_flag_music_selector/seq/1")
            if self.mode_id == Selectors.RhythmFlagMusicMode.rhythm:
                pass
                if not self.dynamic <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.dynamic, None, u"/types/rhythm_flag_music_selector/seq/2")

            if self.has_inline_colour:
                pass
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, None, u"/types/rhythm_flag_music_selector/seq/3")

            if  ((self.has_inline_colour) and (self.has_fixed_colour != 0)) :
                pass

            self._dirty = False

        @property
        def has_inline_colour(self):
            if hasattr(self, '_m_has_inline_colour'):
                return self._m_has_inline_colour

            self._m_has_inline_colour =  ((self.mode_id == Selectors.RhythmFlagMusicMode.energetic) or (self.mode_id == Selectors.RhythmFlagMusicMode.hopping) or (self.mode_id == Selectors.RhythmFlagMusicMode.rhythm) or (self.mode_id == Selectors.RhythmFlagMusicMode.beat) or (self.mode_id == Selectors.RhythmFlagMusicMode.spray) or (self.mode_id == Selectors.RhythmFlagMusicMode.bounce)) 
            return getattr(self, '_m_has_inline_colour', None)

        def _invalidate_has_inline_colour(self):
            del self._m_has_inline_colour

    class SceneActivate(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Selectors.SceneActivate, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self.scene_type = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Selectors.SceneActivate, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self._io.write_u1(self.scene_type)


        def _check(self):
            self._dirty = False




Selectors.PictureCaptureVideoSelector.unknown_fixed = b'\x02'
