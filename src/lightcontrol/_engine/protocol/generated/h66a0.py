# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import camera_controls
from . import dreamview
from . import dreamview_module
from . import effect_bodies
from . import framing
from . import lamp_reports
from . import power_on
from . import selectors
from . import shared_values
from . import standard_commands
from . import standard_queries
from . import standard_status
from . import upload
from . import video_settings
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H66a0(ReadWriteKaitaiStruct):
    """A TV backlight that uses a three-lens camera to match the colours on screen."""

    class BeatDirection(IntEnum):
        clockwise = 0
        counterclockwise = 1
        centre = 2

    class CameraMode(IntEnum):
        flowing_light = 83
        painting = 85
        windmill = 120
        splash = 132
        spring = 133
        beat = 169

    class ColourChange(IntEnum):
        single = 0
        multi = 1

    class CommandOp(IntEnum):
        power = 1
        brightness = 4
        multi = 5
        strip_direction = 48
        power_on_behaviour = 65
        dreamview_module = 96
        gradual = 163
        display_setting = 169
        relative_brightness = 174

    class FlowDirection(IntEnum):
        left = 0
        right = 1
    def __init__(self, _io=None, _parent=None, _root=None):
        super(H66a0, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(H66a0, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class AckReply(ReadWriteKaitaiStruct):
        def __init__(self, protocol, _io=None, _parent=None, _root=None):
            super(H66a0.AckReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.protocol = protocol

        def _read(self):
            self.opcode = self._io.read_u1()
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass
                self.unknown_upload_prefix = self._io.read_u1()

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(standard_commands.StandardCommands.CommandOp.dreamview_module))) :
                pass
                self.module_setting = self._io.read_u1()

            self.status = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(standard_commands.StandardCommands.CommandOp.dreamview_module))) :
                pass



        def _write__seq(self, io=None):
            super(H66a0.AckReply, self)._write__seq(io)
            self._io.write_u1(self.opcode)
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass
                self._io.write_u1(self.unknown_upload_prefix)

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(standard_commands.StandardCommands.CommandOp.dreamview_module))) :
                pass
                self._io.write_u1(self.module_setting)

            self._io.write_u1(self.status)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(standard_commands.StandardCommands.CommandOp.dreamview_module))) :
                pass

            self._dirty = False

        @property
        def is_success(self):
            if hasattr(self, '_m_is_success'):
                return self._m_is_success

            self._m_is_success = self.status == 0
            return getattr(self, '_m_is_success', None)

        def _invalidate_is_success(self):
            del self._m_is_success
        @property
        def is_upload(self):
            if hasattr(self, '_m_is_upload'):
                return self._m_is_upload

            self._m_is_upload = self.protocol == int(framing.Framing.Prefix.byte_index_upload)
            return getattr(self, '_m_is_upload', None)

        def _invalidate_is_upload(self):
            del self._m_is_upload
        @property
        def template_status(self):
            """Absolute byte 3 when byte 2 is a template upload prefix."""
            if hasattr(self, '_m_template_status'):
                return self._m_template_status

            if  ((self.is_upload) and (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.layered_effect))) :
                pass
                self._m_template_status = KaitaiStream.byte_array_index(self.unknown_tail, 0)

            return getattr(self, '_m_template_status', None)

        def _invalidate_template_status(self):
            del self._m_template_status
        @property
        def template_success(self):
            if hasattr(self, '_m_template_success'):
                return self._m_template_success

            if  ((self.is_upload) and (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.layered_effect))) :
                pass
                self._m_template_success = self.template_status == 0

            return getattr(self, '_m_template_success', None)

        def _invalidate_template_success(self):
            del self._m_template_success

    class AppliedArea(ReadWriteKaitaiStruct):
        """Width 0 is the canonical encoding for width 10; 0x00 and 0xa0 are therefore both full width at index 0 but stay byte-distinct and must round-trip unchanged.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.AppliedArea, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.width_tenths = self._io.read_bits_int_be(4)
            self.start_tenths = self._io.read_bits_int_be(4)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.AppliedArea, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.width_tenths)
            self._io.write_bits_int_be(4, self.start_tenths)


        def _check(self):
            self._dirty = False


    class BlackBorder(ReadWriteKaitaiStruct):
        """Whether picture borders are ignored. The reply's preceding length byte is not used to locate this value; an invalid boolean cannot confirm a setting.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BlackBorder, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            if not self.is_on <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_on, self._io, u"/types/black_border/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BlackBorder, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            if not self.is_on <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_on, None, u"/types/black_border/seq/0")
            self._dirty = False


    class BlackBorderReply(ReadWriteKaitaiStruct):
        """Whether picture borders are ignored. The reply's preceding length byte is not used to locate this value; an invalid boolean cannot confirm a setting.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BlackBorderReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BlackBorderReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class BlankScreen(ReadWriteKaitaiStruct):
        """Whether a blank screen turns the strip off, how blank is detected, and each detection's delay."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BlankScreen, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            if not self.is_on <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_on, self._io, u"/types/blank_screen/seq/0")
            self.detection = KaitaiStream.resolve_enum(video_settings.VideoSettings.BlankScreenDetection, self._io.read_u1())
            self.low_brightness_seconds = self._io.read_u2le()
            self.same_tone_seconds = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BlankScreen, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(int(self.detection))
            self._io.write_u2le(self.low_brightness_seconds)
            self._io.write_u2le(self.same_tone_seconds)


        def _check(self):
            if not self.is_on <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_on, None, u"/types/blank_screen/seq/0")
            self._dirty = False


    class BlankScreenReply(ReadWriteKaitaiStruct):
        """Whether a blank screen turns the strip off, how blank is detected, and each detection's delay."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BlankScreenReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.detection = KaitaiStream.resolve_enum(video_settings.VideoSettings.BlankScreenDetection, self._io.read_u1())
            self.low_brightness_seconds = self._io.read_u2le()
            self.same_tone_seconds = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BlankScreenReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(int(self.detection))
            self._io.write_u2le(self.low_brightness_seconds)
            self._io.write_u2le(self.same_tone_seconds)


        def _check(self):
            self._dirty = False


    class BloomTail(ReadWriteKaitaiStruct):
        """Bloom tail; explicit styles set both speeds. Variable no-rhythm speed is reconstructed."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BloomTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.no_rhythm_speed = self._io.read_u1()
            self.rhythm_speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BloomTail, self)._write__seq(io)
            self._io.write_u1(self.no_rhythm_speed)
            self._io.write_u1(self.rhythm_speed)


        def _check(self):
            self._dirty = False


    class BrightnessBlock(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BrightnessBlock, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scope_start = self._io.read_u1()
            self.scope_end = self._io.read_u1()
            self.order = KaitaiStream.resolve_enum(shared_values.SharedValues.BrightnessOrder, self._io.read_u1())
            self.speed = self._io.read_u1()
            self.brightest_retention = self._io.read_u1()
            self.darkest_retention = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BrightnessBlock, self)._write__seq(io)
            self._io.write_u1(self.scope_start)
            self._io.write_u1(self.scope_end)
            self._io.write_u1(int(self.order))
            self._io.write_u1(self.speed)
            self._io.write_u1(self.brightest_retention)
            self._io.write_u1(self.darkest_retention)


        def _check(self):
            self._dirty = False


    class BrightnessCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BrightnessCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, self._io, u"/types/brightness_cmd/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BrightnessCmd, self)._write__seq(io)
            self._io.write_u1(self.percent)


        def _check(self):
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, None, u"/types/brightness_cmd/seq/0")
            self._dirty = False


    class BrightnessReply(ReadWriteKaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.BrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class CalibrationReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CalibrationReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.calibrated = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.CalibrationReply, self)._write__seq(io)
            self._io.write_u1(self.calibrated)


        def _check(self):
            self._dirty = False


    class Camera(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Camera, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H66a0.CameraMode, self._io.read_u1())
            if not isinstance(self.mode, H66a0.CameraMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/camera/seq/0")
            self.num_palette = self._io.read_u1()
            if not self.num_palette >= (2 if self.mode == H66a0.CameraMode.windmill else 1):
                raise kaitaistruct.ValidationLessThanError((2 if self.mode == H66a0.CameraMode.windmill else 1), self.num_palette, self._io, u"/types/camera/seq/1")
            if not self.num_palette <= 8:
                raise kaitaistruct.ValidationGreaterThanError(8, self.num_palette, self._io, u"/types/camera/seq/1")
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            _on = self.mode
            if _on == H66a0.CameraMode.beat:
                pass
                self.tail = H66a0.CameraBeat(self._io, self, self._root)
                self.tail._read()
            elif _on == H66a0.CameraMode.flowing_light:
                pass
                self.tail = H66a0.CameraDirection(self._io, self, self._root)
                self.tail._read()
            elif _on == H66a0.CameraMode.painting:
                pass
                self.tail = H66a0.CameraPainting(self._io, self, self._root)
                self.tail._read()
            elif _on == H66a0.CameraMode.splash:
                pass
                self.tail = H66a0.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H66a0.CameraMode.spring:
                pass
                self.tail = H66a0.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H66a0.CameraMode.windmill:
                pass
                self.tail = H66a0.Empty(self._io, self, self._root)
                self.tail._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/camera/seq/4")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            _on = self.mode
            if _on == H66a0.CameraMode.beat:
                pass
                self.tail._fetch_instances()
            elif _on == H66a0.CameraMode.flowing_light:
                pass
                self.tail._fetch_instances()
            elif _on == H66a0.CameraMode.painting:
                pass
                self.tail._fetch_instances()
            elif _on == H66a0.CameraMode.splash:
                pass
                self.tail._fetch_instances()
            elif _on == H66a0.CameraMode.spring:
                pass
                self.tail._fetch_instances()
            elif _on == H66a0.CameraMode.windmill:
                pass
                self.tail._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.Camera, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            _on = self.mode
            if _on == H66a0.CameraMode.beat:
                pass
                self.tail._write__seq(self._io)
            elif _on == H66a0.CameraMode.flowing_light:
                pass
                self.tail._write__seq(self._io)
            elif _on == H66a0.CameraMode.painting:
                pass
                self.tail._write__seq(self._io)
            elif _on == H66a0.CameraMode.splash:
                pass
                self.tail._write__seq(self._io)
            elif _on == H66a0.CameraMode.spring:
                pass
                self.tail._write__seq(self._io)
            elif _on == H66a0.CameraMode.windmill:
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
            if not isinstance(self.mode, H66a0.CameraMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/camera/seq/0")
            if not self.num_palette >= (2 if self.mode == H66a0.CameraMode.windmill else 1):
                raise kaitaistruct.ValidationLessThanError((2 if self.mode == H66a0.CameraMode.windmill else 1), self.num_palette, None, u"/types/camera/seq/1")
            if not self.num_palette <= 8:
                raise kaitaistruct.ValidationGreaterThanError(8, self.num_palette, None, u"/types/camera/seq/1")
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            _on = self.mode
            if _on == H66a0.CameraMode.beat:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H66a0.CameraMode.flowing_light:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H66a0.CameraMode.painting:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H66a0.CameraMode.splash:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H66a0.CameraMode.spring:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H66a0.CameraMode.windmill:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/camera/seq/4")

            self._dirty = False


    class CameraBeat(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CameraBeat, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.prefix = self._io.read_bytes(1)
            if not self.prefix == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.prefix, self._io, u"/types/camera_beat/seq/0")
            self.direction = KaitaiStream.resolve_enum(H66a0.BeatDirection, self._io.read_u1())
            if not isinstance(self.direction, H66a0.BeatDirection):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, self._io, u"/types/camera_beat/seq/1")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.CameraBeat, self)._write__seq(io)
            self._io.write_bytes(self.prefix)
            self._io.write_u1(int(self.direction))


        def _check(self):
            if len(self.prefix) != 1:
                raise kaitaistruct.ConsistencyError(u"prefix", 1, len(self.prefix))
            if not self.prefix == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.prefix, None, u"/types/camera_beat/seq/0")
            if not isinstance(self.direction, H66a0.BeatDirection):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, None, u"/types/camera_beat/seq/1")
            self._dirty = False


    class CameraDirection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CameraDirection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.direction = KaitaiStream.resolve_enum(H66a0.FlowDirection, self._io.read_u1())
            if not isinstance(self.direction, H66a0.FlowDirection):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, self._io, u"/types/camera_direction/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.CameraDirection, self)._write__seq(io)
            self._io.write_u1(int(self.direction))


        def _check(self):
            if not isinstance(self.direction, H66a0.FlowDirection):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, None, u"/types/camera_direction/seq/0")
            self._dirty = False


    class CameraPainting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CameraPainting, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.colour_change = KaitaiStream.resolve_enum(H66a0.ColourChange, self._io.read_u1())
            if not isinstance(self.colour_change, H66a0.ColourChange):
                raise kaitaistruct.ValidationNotInEnumError(self.colour_change, self._io, u"/types/camera_painting/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.CameraPainting, self)._write__seq(io)
            self._io.write_u1(int(self.colour_change))


        def _check(self):
            if not isinstance(self.colour_change, H66a0.ColourChange):
                raise kaitaistruct.ValidationNotInEnumError(self.colour_change, None, u"/types/camera_painting/seq/0")
            self._dirty = False


    class CameraReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CameraReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.status = KaitaiStream.resolve_enum(camera_controls.CameraControls.CameraStatus, self._io.read_u1())
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.CameraReply, self)._write__seq(io)
            self._io.write_u1(int(self.status))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class ColourMode(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.ColourMode, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(standard_status.StandardStatus.ColourMode, self._io.read_u1())
            if not  ((self.mode == standard_status.StandardStatus.ColourMode.static) or (self.mode == standard_status.StandardStatus.ColourMode.scene) or (self.mode == standard_status.StandardStatus.ColourMode.diy) or (self.mode == standard_status.StandardStatus.ColourMode.music_indicator) or (self.mode == standard_status.StandardStatus.ColourMode.music) or (self.mode == standard_status.StandardStatus.ColourMode.video)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.mode, self._io, u"/types/colour_mode/seq/0")
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H66a0.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.StyledMusicReply(True, _io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H66a0.ModeIndicator(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H66a0.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H66a0.StaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.video:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H66a0.VideoState(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes(16)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.video:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.ColourMode, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    if len(self._raw_mode_body) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 16, len(self._raw_mode_body))
                    parent.write_bytes(self._raw_mode_body)
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    if len(self._raw_mode_body) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 16, len(self._raw_mode_body))
                    parent.write_bytes(self._raw_mode_body)
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    if len(self._raw_mode_body) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 16, len(self._raw_mode_body))
                    parent.write_bytes(self._raw_mode_body)
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    if len(self._raw_mode_body) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 16, len(self._raw_mode_body))
                    parent.write_bytes(self._raw_mode_body)
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    if len(self._raw_mode_body) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 16, len(self._raw_mode_body))
                    parent.write_bytes(self._raw_mode_body)
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.video:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    if len(self._raw_mode_body) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 16, len(self._raw_mode_body))
                    parent.write_bytes(self._raw_mode_body)
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            else:
                pass
                self._io.write_bytes(self.mode_body)


        def _check(self):
            if not  ((self.mode == standard_status.StandardStatus.ColourMode.static) or (self.mode == standard_status.StandardStatus.ColourMode.scene) or (self.mode == standard_status.StandardStatus.ColourMode.diy) or (self.mode == standard_status.StandardStatus.ColourMode.music_indicator) or (self.mode == standard_status.StandardStatus.ColourMode.music) or (self.mode == standard_status.StandardStatus.ColourMode.video)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.mode, None, u"/types/colour_mode/seq/0")
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                if self.mode_body.short_uploads != True:
                    raise kaitaistruct.ConsistencyError(u"mode_body", True, self.mode_body.short_uploads)
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == standard_status.StandardStatus.ColourMode.video:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            else:
                pass
                if len(self.mode_body) != 16:
                    raise kaitaistruct.ConsistencyError(u"mode_body", 16, len(self.mode_body))
            self._dirty = False


    class ColourModeQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.ColourModeQueryBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(standard_queries.StandardQueries.ColourRequest, self._io.read_u1())
            if not isinstance(self.selector, standard_queries.StandardQueries.ColourRequest):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, self._io, u"/types/colour_mode_query_body/seq/0")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/colour_mode_query_body/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.ColourModeQueryBody, self)._write__seq(io)
            self._io.write_u1(int(self.selector))
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.selector, standard_queries.StandardQueries.ColourRequest):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, None, u"/types/colour_mode_query_body/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/colour_mode_query_body/seq/1")

            self._dirty = False


    class CombinedDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CombinedDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.variant = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.len_palette = self._io.read_u1()
            _ = self.len_palette
            if not _ % 3 == 0:
                raise kaitaistruct.ValidationExprError(self.len_palette, self._io, u"/types/combined_diy/seq/2")
            self._raw_palette = self._io.read_bytes(self.len_palette)
            _io__raw_palette = KaitaiStream(BytesIO(self._raw_palette))
            self.palette = H66a0.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.seqlen = self._io.read_u1()
            _ = self.seqlen
            if not _ % 2 == 0:
                raise kaitaistruct.ValidationExprError(self.seqlen, self._io, u"/types/combined_diy/seq/4")
            self.pairs = []
            for i in range(self.seqlen // 2):
                _t_pairs = H66a0.FamilyVariant(self._io, self, self._root)
                try:
                    _t_pairs._read()
                finally:
                    self.pairs.append(_t_pairs)

            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/combined_diy/seq/6")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()
            for i in range(len(self.pairs)):
                pass
                self.pairs[i]._fetch_instances()

            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.CombinedDiy, self)._write__seq(io)
            self._io.write_u1(self.variant)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.len_palette)
            _io__raw_palette = KaitaiStream(BytesIO(bytearray(self.len_palette)))
            self._io.add_child_stream(_io__raw_palette)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_palette))
            def handler(parent, _io__raw_palette=_io__raw_palette):
                self._raw_palette = _io__raw_palette.to_byte_array()
                if len(self._raw_palette) != self.len_palette:
                    raise kaitaistruct.ConsistencyError(u"raw(palette)", self.len_palette, len(self._raw_palette))
                parent.write_bytes(self._raw_palette)
            _io__raw_palette.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.palette._write__seq(_io__raw_palette)
            self._io.write_u1(self.seqlen)
            for i in range(len(self.pairs)):
                pass
                self.pairs[i]._write__seq(self._io)

            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            _ = self.len_palette
            if not _ % 3 == 0:
                raise kaitaistruct.ValidationExprError(self.len_palette, None, u"/types/combined_diy/seq/2")
            if self.palette._root != self._root:
                raise kaitaistruct.ConsistencyError(u"palette", self._root, self.palette._root)
            if self.palette._parent != self:
                raise kaitaistruct.ConsistencyError(u"palette", self, self.palette._parent)
            _ = self.seqlen
            if not _ % 2 == 0:
                raise kaitaistruct.ValidationExprError(self.seqlen, None, u"/types/combined_diy/seq/4")
            if len(self.pairs) != self.seqlen // 2:
                raise kaitaistruct.ConsistencyError(u"pairs", self.seqlen // 2, len(self.pairs))
            for i in range(len(self.pairs)):
                pass
                if self.pairs[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"pairs", self._root, self.pairs[i]._root)
                if self.pairs[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"pairs", self, self.pairs[i]._parent)

            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/combined_diy/seq/6")

            self._dirty = False


    class Command(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Command, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview_module.DreamviewModule.Selector, self._io.read_u1())
            if not isinstance(self.setting, dreamview_module.DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, self._io, u"/types/command/seq/0")
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.MemberLevel(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.MemberConnection(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Flag(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Sample(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Flag(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Sound(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.SwitchWrite(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.Command, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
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
            elif _on == dreamview_module.DreamviewModule.Selector.members:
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
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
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
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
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
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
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
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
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
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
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
            if not isinstance(self.setting, dreamview_module.DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, None, u"/types/command/seq/0")
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class CommandWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(H66a0.CommandOp, self._io.read_u1())
            if not isinstance(self.opcode, H66a0.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H66a0.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.BrightnessCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.display_setting:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.DisplaySetting(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Command(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.FlagCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.PowerCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Setting(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.relative_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.RelativeBrightness(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H66a0.CommandOp.strip_direction:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.InstallationDiagram(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.opcode
            if _on == H66a0.CommandOp.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.display_setting:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.gradual:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.multi:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.power:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.power_on_behaviour:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.relative_brightness:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CommandOp.strip_direction:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.CommandWrite, self)._write__seq(io)
            self._io.write_u1(int(self.opcode))
            _on = self.opcode
            if _on == H66a0.CommandOp.brightness:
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
            elif _on == H66a0.CommandOp.display_setting:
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
            elif _on == H66a0.CommandOp.dreamview_module:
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
            elif _on == H66a0.CommandOp.gradual:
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
            elif _on == H66a0.CommandOp.multi:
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
            elif _on == H66a0.CommandOp.power:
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
            elif _on == H66a0.CommandOp.power_on_behaviour:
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
            elif _on == H66a0.CommandOp.relative_brightness:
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
            elif _on == H66a0.CommandOp.strip_direction:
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


        def _check(self):
            if not isinstance(self.opcode, H66a0.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, None, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H66a0.CommandOp.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.display_setting:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.dreamview_module:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.gradual:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.multi:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.power_on_behaviour:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.relative_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H66a0.CommandOp.strip_direction:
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


    class ConnectionsReply(ReadWriteKaitaiStruct):
        """One byte per member slot, in group order; zero means not connected."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.ConnectionsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.connected = []
            for i in range(10):
                self.connected.append(self._io.read_u1())

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.connected)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.ConnectionsReply, self)._write__seq(io)
            for i in range(len(self.connected)):
                pass
                self._io.write_u1(self.connected[i])

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.connected) != 10:
                raise kaitaistruct.ConsistencyError(u"connected", 10, len(self.connected))
            for i in range(len(self.connected)):
                pass

            self._dirty = False


    class CustomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.CustomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.piece_ics = self._io.read_u1()
            self.gap_ics = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.CustomSelection, self)._write__seq(io)
            self._io.write_u1(self.piece_ics)
            self._io.write_u1(self.gap_ics)


        def _check(self):
            self._dirty = False


    class DayAndNightTail(ReadWriteKaitaiStruct):
        """Day and Night tail; piece count is not logical segment count."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DayAndNightTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.piece_count = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.gradient = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.DayAndNightTail, self)._write__seq(io)
            self._io.write_u1(self.piece_count)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.gradient)


        def _check(self):
            self._dirty = False


    class DetailReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DetailReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(lamp_reports.LampReports.DetailKind, self._io.read_u1())
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.LightStatusReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.DetailReply, self)._write__seq(io)
            self._io.write_u1(int(self.kind))
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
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
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class DisplaySetting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DisplaySetting, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(video_settings.VideoSettings.DisplaySettingId, self._io.read_u1())
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.calibrate_white_balance) or (self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, self._io, u"/types/display_setting/seq/0")
            self.len = self._io.read_u1()
            if not self.len == (6 if self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen else (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if self.setting == video_settings.VideoSettings.DisplaySettingId.black_border else 0))):
                raise kaitaistruct.ValidationNotEqualError((6 if self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen else (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if self.setting == video_settings.VideoSettings.DisplaySettingId.black_border else 0))), self.len, self._io, u"/types/display_setting/seq/1")
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H66a0.BlackBorder(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H66a0.BlankScreen(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H66a0.HdrContrast(_io__raw_payload, self, self._root)
                self.payload._read()
            else:
                pass
                self.payload = self._io.read_bytes(self.len)
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/display_setting/seq/3")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                self.payload._fetch_instances()
            else:
                pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.DisplaySetting, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            self._io.write_u1(self.len)
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray(self.len)))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.len))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != self.len:
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", self.len, len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray(self.len)))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.len))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != self.len:
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", self.len, len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray(self.len)))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.len))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != self.len:
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", self.len, len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            else:
                pass
                self._io.write_bytes(self.payload)
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.calibrate_white_balance) or (self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/display_setting/seq/0")
            if not self.len == (6 if self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen else (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if self.setting == video_settings.VideoSettings.DisplaySettingId.black_border else 0))):
                raise kaitaistruct.ValidationNotEqualError((6 if self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen else (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if self.setting == video_settings.VideoSettings.DisplaySettingId.black_border else 0))), self.len, None, u"/types/display_setting/seq/1")
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            else:
                pass
                if len(self.payload) != self.len:
                    raise kaitaistruct.ConsistencyError(u"payload", self.len, len(self.payload))
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/display_setting/seq/3")

            self._dirty = False


    class DisplaySettingQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DisplaySettingQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(video_settings.VideoSettings.DisplaySettingId, self._io.read_u1())
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, self._io, u"/types/display_setting_query/seq/0")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/display_setting_query/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.DisplaySettingQuery, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/display_setting_query/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/display_setting_query/seq/1")

            self._dirty = False


    class DisplaySettingState(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DisplaySettingState, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(video_settings.VideoSettings.DisplaySettingId, self._io.read_u1())
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, self._io, u"/types/display_setting_state/seq/0")
            self.len = self._io.read_u1()
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                self.payload = H66a0.BlackBorderReply(self._io, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self.payload = H66a0.BlankScreenReply(self._io, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                self.payload = H66a0.HdrContrastReply(self._io, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated:
                pass
                self.payload = H66a0.CalibrationReply(self._io, self, self._root)
                self.payload._read()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated:
                pass
                self.payload._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.DisplaySettingState, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            self._io.write_u1(self.len)
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                self.payload._write__seq(self._io)
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self.payload._write__seq(self._io)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                self.payload._write__seq(self._io)
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated:
                pass
                self.payload._write__seq(self._io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/display_setting_state/seq/0")
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            self._dirty = False


    class Distribution(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Distribution, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.backwards = self._io.read_bits_int_be(1) != 0
            self.unknown_extensions = self._io.read_bits_int_be(3)
            self.method = self._io.read_bits_int_be(4)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.Distribution, self)._write__seq(io)
            self._io.write_bits_int_be(1, int(self.backwards))
            self._io.write_bits_int_be(3, self.unknown_extensions)
            self._io.write_bits_int_be(4, self.method)


        def _check(self):
            self._dirty = False


    class DiyPalette(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DiyPalette, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.colours = []
            i = 0
            while not self._io.is_eof():
                _t_colours = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_colours._read()
                finally:
                    self.colours.append(_t_colours)
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H66a0.DiyPalette, self)._write__seq(io)
            for i in range(len(self.colours)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"colours", 0, self._io.size() - self._io.pos())
                self.colours[i]._write__seq(self._io)

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"colours", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.colours)):
                pass

            self._dirty = False


    class DiyReply(ReadWriteKaitaiStruct):
        """The reference reads a signed number. Keep its unsigned wire identity for comparison with outgoing selectors."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DiyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.signed_code = self._io.read_s2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.DiyReply, self)._write__seq(io)
            self._io.write_s2le(self.signed_code)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def code(self):
            if hasattr(self, '_m_code'):
                return self._m_code

            self._m_code = self.signed_code & 65535
            return getattr(self, '_m_code', None)

        def _invalidate_code(self):
            del self._m_code

    class DiySelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DiySelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.DiySelector, self)._write__seq(io)
            self._io.write_u2le(self.code)


        def _check(self):
            self._dirty = False


    class DreamviewModuleReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DreamviewModuleReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview_module.DreamviewModule.Selector, self._io.read_u1())
            if not isinstance(self.setting, dreamview_module.DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, self._io, u"/types/dreamview_module_reply/seq/0")
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.LevelsReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.ConnectionsReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.SampleReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.SoundReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
                pass
                self.body._fetch_instances()
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.DreamviewModuleReply, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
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
            elif _on == dreamview_module.DreamviewModule.Selector.members:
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
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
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
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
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
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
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
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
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
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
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
            if not isinstance(self.setting, dreamview_module.DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, None, u"/types/dreamview_module_reply/seq/0")
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.same_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.sample:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.saturation:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.sound:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == dreamview_module.DreamviewModule.Selector.switch:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class DreamviewReportReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.DreamviewReportReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(lamp_reports.LampReports.DreamviewKind, self._io.read_u1())
            if self.kind == lamp_reports.LampReports.DreamviewKind.switch:
                pass
                self.is_on = self._io.read_u1()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.kind == lamp_reports.LampReports.DreamviewKind.switch:
                pass



        def _write__seq(self, io=None):
            super(H66a0.DreamviewReportReply, self)._write__seq(io)
            self._io.write_u1(int(self.kind))
            if self.kind == lamp_reports.LampReports.DreamviewKind.switch:
                pass
                self._io.write_u1(self.is_on)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.kind == lamp_reports.LampReports.DreamviewKind.switch:
                pass

            self._dirty = False


    class EffectLayer(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.EffectLayer, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.applied_area = H66a0.AppliedArea(self._io, self, self._root)
            self.applied_area._read()
            self.selection = H66a0.LayerSelection(self._io, self, self._root)
            self.selection._read()
            self.layer_flags = H66a0.LayerFlags(self._io, self, self._root)
            self.layer_flags._read()
            self.num_brightness_blocks = self._io.read_u1()
            self.brightness_blocks = []
            for i in range(self.num_brightness_blocks):
                _t_brightness_blocks = H66a0.BrightnessBlock(self._io, self, self._root)
                try:
                    _t_brightness_blocks._read()
                finally:
                    self.brightness_blocks.append(_t_brightness_blocks)

            self.distribution = H66a0.Distribution(self._io, self, self._root)
            self.distribution._read()
            self.colour_speed = self._io.read_u1()
            self.colour_retention = self._io.read_u1()
            self.num_palette = self._io.read_u1()
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            self.selected_area_movement = H66a0.Movement(self._io, self, self._root)
            self.selected_area_movement._read()
            self.overall_movement = H66a0.Movement(self._io, self, self._root)
            self.overall_movement._read()
            self.priority = self._io.read_u1()
            self.excess = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.applied_area._fetch_instances()
            self.selection._fetch_instances()
            self.layer_flags._fetch_instances()
            for i in range(len(self.brightness_blocks)):
                pass
                self.brightness_blocks[i]._fetch_instances()

            self.distribution._fetch_instances()
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            self.selected_area_movement._fetch_instances()
            self.overall_movement._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.EffectLayer, self)._write__seq(io)
            self.applied_area._write__seq(self._io)
            self.selection._write__seq(self._io)
            self.layer_flags._write__seq(self._io)
            self._io.write_u1(self.num_brightness_blocks)
            for i in range(len(self.brightness_blocks)):
                pass
                self.brightness_blocks[i]._write__seq(self._io)

            self.distribution._write__seq(self._io)
            self._io.write_u1(self.colour_speed)
            self._io.write_u1(self.colour_retention)
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            self.selected_area_movement._write__seq(self._io)
            self.overall_movement._write__seq(self._io)
            self._io.write_u1(self.priority)
            self._io.write_bytes(self.excess)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"excess", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.applied_area._root != self._root:
                raise kaitaistruct.ConsistencyError(u"applied_area", self._root, self.applied_area._root)
            if self.applied_area._parent != self:
                raise kaitaistruct.ConsistencyError(u"applied_area", self, self.applied_area._parent)
            if self.selection._root != self._root:
                raise kaitaistruct.ConsistencyError(u"selection", self._root, self.selection._root)
            if self.selection._parent != self:
                raise kaitaistruct.ConsistencyError(u"selection", self, self.selection._parent)
            if self.layer_flags._root != self._root:
                raise kaitaistruct.ConsistencyError(u"layer_flags", self._root, self.layer_flags._root)
            if self.layer_flags._parent != self:
                raise kaitaistruct.ConsistencyError(u"layer_flags", self, self.layer_flags._parent)
            if len(self.brightness_blocks) != self.num_brightness_blocks:
                raise kaitaistruct.ConsistencyError(u"brightness_blocks", self.num_brightness_blocks, len(self.brightness_blocks))
            for i in range(len(self.brightness_blocks)):
                pass
                if self.brightness_blocks[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"brightness_blocks", self._root, self.brightness_blocks[i]._root)
                if self.brightness_blocks[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"brightness_blocks", self, self.brightness_blocks[i]._parent)

            if self.distribution._root != self._root:
                raise kaitaistruct.ConsistencyError(u"distribution", self._root, self.distribution._root)
            if self.distribution._parent != self:
                raise kaitaistruct.ConsistencyError(u"distribution", self, self.distribution._parent)
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            if self.selected_area_movement._root != self._root:
                raise kaitaistruct.ConsistencyError(u"selected_area_movement", self._root, self.selected_area_movement._root)
            if self.selected_area_movement._parent != self:
                raise kaitaistruct.ConsistencyError(u"selected_area_movement", self, self.selected_area_movement._parent)
            if self.overall_movement._root != self._root:
                raise kaitaistruct.ConsistencyError(u"overall_movement", self._root, self.overall_movement._root)
            if self.overall_movement._parent != self:
                raise kaitaistruct.ConsistencyError(u"overall_movement", self, self.overall_movement._parent)
            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = ((17 + self.num_brightness_blocks * 6) + self.num_palette * 3) + len(self.excess)
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size

    class Empty(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Empty, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            pass
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.Empty, self)._write__seq(io)


        def _check(self):
            self._dirty = False


    class EnergeticTail(ReadWriteKaitaiStruct):
        """The fixed colour is truncated to the low byte of its packed RGB value."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.EnergeticTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.fixed_colour = self._io.read_u1()
            self.colour_low_byte = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.EnergeticTail, self)._write__seq(io)
            self._io.write_u1(self.fixed_colour)
            self._io.write_u1(self.colour_low_byte)


        def _check(self):
            self._dirty = False


    class FamilyVariant(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.FamilyVariant, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = self._io.read_u1()
            self.variant = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.FamilyVariant, self)._write__seq(io)
            self._io.write_u1(self.family)
            self._io.write_u1(self.variant)


        def _check(self):
            self._dirty = False


    class Flag(ReadWriteKaitaiStruct):
        """DreamView off (0) or on (1); also saturation as a percentage."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Flag, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.Flag, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class FlagCmd(ReadWriteKaitaiStruct):
        """Boolean register body; byte 0 carries 0 or 1 and the remaining bytes are zero."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.FlagCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/flag_cmd/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.FlagCmd, self)._write__seq(io)
            self._io.write_u1(self.value)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/flag_cmd/seq/1")

            self._dirty = False


    class FlagReply(ReadWriteKaitaiStruct):
        """DreamView off (0) or on (1); also saturation as a percentage."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.FlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.FlagReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class FountainTail(ReadWriteKaitaiStruct):
        """Fountain tail: start point, piece length (reconstructed), piece count and speed."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.FountainTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.start_point = self._io.read_u1()
            self.piece_len = self._io.read_u1()
            self.piece_num = self._io.read_u1()
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.FountainTail, self)._write__seq(io)
            self._io.write_u1(self.start_point)
            self._io.write_u1(self.piece_len)
            self._io.write_u1(self.piece_num)
            self._io.write_u1(self.speed)


        def _check(self):
            self._dirty = False


    class FourStyleVideoSelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.FourStyleVideoSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.source = KaitaiStream.resolve_enum(selectors.Selectors.VideoSource, self._io.read_u1())
            if not  ((self.source == selectors.Selectors.VideoSource.movie) or (self.source == selectors.Selectors.VideoSource.game)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.source, self._io, u"/types/four_style_video_selector/seq/0")
            self.picture_style = self._io.read_u1()
            if not self.picture_style >= 8:
                raise kaitaistruct.ValidationLessThanError(8, self.picture_style, self._io, u"/types/four_style_video_selector/seq/1")
            if not self.picture_style <= 11:
                raise kaitaistruct.ValidationGreaterThanError(11, self.picture_style, self._io, u"/types/four_style_video_selector/seq/1")
            self.saturation = self._io.read_u1()
            if not self.saturation >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.saturation, self._io, u"/types/four_style_video_selector/seq/2")
            if not self.saturation <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.saturation, self._io, u"/types/four_style_video_selector/seq/2")
            self.sound_effects = self._io.read_u1()
            if not self.sound_effects <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.sound_effects, self._io, u"/types/four_style_video_selector/seq/3")
            self.unknown_fixed = self._io.read_bytes(1)
            if not self.unknown_fixed == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.unknown_fixed, self._io, u"/types/four_style_video_selector/seq/4")
            self.softness = self._io.read_u1()
            if not self.softness >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.softness, self._io, u"/types/four_style_video_selector/seq/5")
            if not self.softness <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.softness, self._io, u"/types/four_style_video_selector/seq/5")
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.FourStyleVideoSelector, self)._write__seq(io)
            self._io.write_u1(int(self.source))
            self._io.write_u1(self.picture_style)
            self._io.write_u1(self.saturation)
            self._io.write_u1(self.sound_effects)
            self._io.write_bytes(self.unknown_fixed)
            self._io.write_u1(self.softness)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.source == selectors.Selectors.VideoSource.movie) or (self.source == selectors.Selectors.VideoSource.game)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.source, None, u"/types/four_style_video_selector/seq/0")
            if not self.picture_style >= 8:
                raise kaitaistruct.ValidationLessThanError(8, self.picture_style, None, u"/types/four_style_video_selector/seq/1")
            if not self.picture_style <= 11:
                raise kaitaistruct.ValidationGreaterThanError(11, self.picture_style, None, u"/types/four_style_video_selector/seq/1")
            if not self.saturation >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.saturation, None, u"/types/four_style_video_selector/seq/2")
            if not self.saturation <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.saturation, None, u"/types/four_style_video_selector/seq/2")
            if not self.sound_effects <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.sound_effects, None, u"/types/four_style_video_selector/seq/3")
            if len(self.unknown_fixed) != 1:
                raise kaitaistruct.ConsistencyError(u"unknown_fixed", 1, len(self.unknown_fixed))
            if not self.unknown_fixed == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.unknown_fixed, None, u"/types/four_style_video_selector/seq/4")
            if not self.softness >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.softness, None, u"/types/four_style_video_selector/seq/5")
            if not self.softness <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.softness, None, u"/types/four_style_video_selector/seq/5")
            self._dirty = False


    class HardwareQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.HardwareQueryBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(1)
            if not self.selector == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.selector, self._io, u"/types/hardware_query_body/seq/0")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/hardware_query_body/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.HardwareQueryBody, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.selector) != 1:
                raise kaitaistruct.ConsistencyError(u"selector", 1, len(self.selector))
            if not self.selector == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.selector, None, u"/types/hardware_query_body/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/hardware_query_body/seq/1")

            self._dirty = False


    class HardwareVersionReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.HardwareVersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.prefix = self._io.read_bytes(1)
            if not self.prefix == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.prefix, self._io, u"/types/hardware_version_reply/seq/0")
            self.text_bytes = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.HardwareVersionReply, self)._write__seq(io)
            self._io.write_bytes(self.prefix)
            self._io.write_bytes(self.text_bytes)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"text_bytes", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.prefix) != 1:
                raise kaitaistruct.ConsistencyError(u"prefix", 1, len(self.prefix))
            if not self.prefix == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.prefix, None, u"/types/hardware_version_reply/seq/0")
            self._dirty = False


    class HdrContrast(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.HdrContrast, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.enabled = self._io.read_u1()
            if not self.enabled == 1:
                raise kaitaistruct.ValidationNotEqualError(1, self.enabled, self._io, u"/types/hdr_contrast/seq/0")
            self.position = self._io.read_u1()
            if not self.position >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.position, self._io, u"/types/hdr_contrast/seq/1")
            if not self.position <= 4:
                raise kaitaistruct.ValidationGreaterThanError(4, self.position, self._io, u"/types/hdr_contrast/seq/1")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.HdrContrast, self)._write__seq(io)
            self._io.write_u1(self.enabled)
            self._io.write_u1(self.position)


        def _check(self):
            if not self.enabled == 1:
                raise kaitaistruct.ValidationNotEqualError(1, self.enabled, None, u"/types/hdr_contrast/seq/0")
            if not self.position >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.position, None, u"/types/hdr_contrast/seq/1")
            if not self.position <= 4:
                raise kaitaistruct.ValidationGreaterThanError(4, self.position, None, u"/types/hdr_contrast/seq/1")
            self._dirty = False


    class HdrContrastReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.HdrContrastReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.enabled = self._io.read_u1()
            self.position = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.HdrContrastReply, self)._write__seq(io)
            self._io.write_u1(self.enabled)
            self._io.write_u1(self.position)


        def _check(self):
            self._dirty = False


    class HoppingTail(ReadWriteKaitaiStruct):
        """Hopping tail: background RGB, relative brightness, speed and piece bounds (speed and piece ranges reconstructed)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.HoppingTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.background = shared_values.SharedValues.Rgb(self._io)
            self.background._read()
            self.rel_brightness = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.piece_length_min = self._io.read_u1()
            self.piece_length_max = self._io.read_u1()
            self.piece_count_min = self._io.read_u1()
            self.piece_count_max = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.background._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.HoppingTail, self)._write__seq(io)
            self.background._write__seq(self._io)
            self._io.write_u1(self.rel_brightness)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.piece_length_min)
            self._io.write_u1(self.piece_length_max)
            self._io.write_u1(self.piece_count_min)
            self._io.write_u1(self.piece_count_max)


        def _check(self):
            self._dirty = False


    class InstallationDiagram(ReadWriteKaitaiStruct):
        """How the strip runs around the TV, as one of four diagrams (3, 4, 2 and 5, in the order shown)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.InstallationDiagram, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.InstallationDiagram, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class LampReportsBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LampReportsBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.LampReportsBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class LampReportsReply(ReadWriteKaitaiStruct):
        """What the lamp sends unasked after a change.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LampReportsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.report = KaitaiStream.resolve_enum(lamp_reports.LampReports.Report, self._io.read_u1())
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail) or (self.report == lamp_reports.LampReports.Report.members) or (self.report == lamp_reports.LampReports.Report.dreamview)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, self._io, u"/types/lamp_reports_reply/seq/0")
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.DetailReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.DreamviewReportReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.MembersReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                self.body._fetch_instances()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self.body._fetch_instances()
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                self.body._fetch_instances()
            elif _on == lamp_reports.LampReports.Report.members:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.LampReportsReply, self)._write__seq(io)
            self._io.write_u1(int(self.report))
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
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
            elif _on == lamp_reports.LampReports.Report.detail:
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
            elif _on == lamp_reports.LampReports.Report.dreamview:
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
            elif _on == lamp_reports.LampReports.Report.members:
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
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail) or (self.report == lamp_reports.LampReports.Report.members) or (self.report == lamp_reports.LampReports.Report.dreamview)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, None, u"/types/lamp_reports_reply/seq/0")
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == lamp_reports.LampReports.Report.members:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class LayerFlags(ReadWriteKaitaiStruct):
        """Brightness algorithm 0..2 and brightness type 0..3; other values are preserved."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LayerFlags, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.brightness_algorithm = self._io.read_bits_int_be(4)
            self.unknown_type_high = self._io.read_bits_int_be(2)
            self.brightness_gradient = self._io.read_bits_int_be(1) != 0
            self.unknown_type_low = self._io.read_bits_int_be(1) != 0
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.LayerFlags, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.brightness_algorithm)
            self._io.write_bits_int_be(2, self.unknown_type_high)
            self._io.write_bits_int_be(1, int(self.brightness_gradient))
            self._io.write_bits_int_be(1, int(self.unknown_type_low))


        def _check(self):
            self._dirty = False


    class LayerRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LayerRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H66a0.EffectLayer(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.LayerRecord, self)._write__seq(io)
            self._io.write_u1(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(bytearray(self.len_body)))
            self._io.add_child_stream(_io__raw_body)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_body))
            def handler(parent, _io__raw_body=_io__raw_body):
                self._raw_body = _io__raw_body.to_byte_array()
                if len(self._raw_body) != self.len_body:
                    raise kaitaistruct.ConsistencyError(u"raw(body)", self.len_body, len(self._raw_body))
                parent.write_bytes(self._raw_body)
            _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.body._write__seq(_io__raw_body)


        def _check(self):
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = 1 + self.len_body
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size

    class LayerSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LayerSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.select_type = KaitaiStream.resolve_enum(shared_values.SharedValues.SelectType, self._io.read_u1())
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                self.parameters = H66a0.CustomSelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                self.parameters = H66a0.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                self.parameters = H66a0.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                self.parameters = H66a0.RandomSelection(self._io, self, self._root)
                self.parameters._read()
            else:
                pass
                self.parameters = H66a0.UnknownSelection(self._io, self, self._root)
                self.parameters._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                self.parameters._fetch_instances()
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                self.parameters._fetch_instances()
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                self.parameters._fetch_instances()
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                self.parameters._fetch_instances()
            else:
                pass
                self.parameters._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.LayerSelection, self)._write__seq(io)
            self._io.write_u1(int(self.select_type))
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                self.parameters._write__seq(self._io)
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                self.parameters._write__seq(self._io)
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                self.parameters._write__seq(self._io)
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                self.parameters._write__seq(self._io)
            else:
                pass
                self.parameters._write__seq(self._io)


        def _check(self):
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                if self.parameters._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parameters", self._root, self.parameters._root)
                if self.parameters._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parameters", self, self.parameters._parent)
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                if self.parameters._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parameters", self._root, self.parameters._root)
                if self.parameters._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parameters", self, self.parameters._parent)
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                if self.parameters._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parameters", self._root, self.parameters._root)
                if self.parameters._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parameters", self, self.parameters._parent)
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                if self.parameters._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parameters", self._root, self.parameters._root)
                if self.parameters._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parameters", self, self.parameters._parent)
            else:
                pass
                if self.parameters._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parameters", self._root, self.parameters._root)
                if self.parameters._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parameters", self, self.parameters._parent)
            self._dirty = False


    class LayeredEffect(ReadWriteKaitaiStruct):
        """Layer-record container used by type-2 catalogue scenes and by Workshop uploads. Both use upload subtype 2.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LayeredEffect, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = H66a0.LayerRecord(self._io, self, self._root)
                try:
                    _t_records._read()
                finally:
                    self.records.append(_t_records)

            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/layered_effect/seq/2")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.records)):
                pass
                self.records[i]._fetch_instances()

            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.LayeredEffect, self)._write__seq(io)
            self._io.write_u1(self.num_records)
            for i in range(len(self.records)):
                pass
                self.records[i]._write__seq(self._io)

            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.records) != self.num_records:
                raise kaitaistruct.ConsistencyError(u"records", self.num_records, len(self.records))
            for i in range(len(self.records)):
                pass
                if self.records[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"records", self._root, self.records[i]._root)
                if self.records[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"records", self, self.records[i]._parent)

            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/layered_effect/seq/2")

            self._dirty = False

        @property
        def header_size(self):
            if hasattr(self, '_m_header_size'):
                return self._m_header_size

            self._m_header_size = 1
            return getattr(self, '_m_header_size', None)

        def _invalidate_header_size(self):
            del self._m_header_size

    class LevelsReply(ReadWriteKaitaiStruct):
        """Brightness by position; position 0 is the lamp itself, then each member in group order."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LevelsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = []
            i = 0
            while not self._io.is_eof():
                self.level.append(self._io.read_u1())
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.level)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.LevelsReply, self)._write__seq(io)
            for i in range(len(self.level)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"level", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.level[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"level", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.level)):
                pass

            self._dirty = False


    class LightStatusReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.LightStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.is_on = self._io.read_bits_int_be(1) != 0
            self.parts = []
            i = 0
            while not self._io.is_eof():
                _t_parts = H66a0.PartStatusReply(self._io, self, self._root)
                try:
                    _t_parts._read()
                finally:
                    self.parts.append(_t_parts)
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.parts)):
                pass
                self.parts[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H66a0.LightStatusReply, self)._write__seq(io)
            self._io.write_bits_int_be(7, self.unknown_flags)
            self._io.write_bits_int_be(1, int(self.is_on))
            for i in range(len(self.parts)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"parts", 0, self._io.size() - self._io.pos())
                self.parts[i]._write__seq(self._io)

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"parts", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.parts)):
                pass
                if self.parts[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parts", self._root, self.parts[i]._root)
                if self.parts[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parts", self, self.parts[i]._parent)

            self._dirty = False


    class MemberConnection(ReadWriteKaitaiStruct):
        """Connects or disconnects one member, numbered from 0 in group order."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.MemberConnection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.member = self._io.read_u1()
            self.connected = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.MemberConnection, self)._write__seq(io)
            self._io.write_u1(self.member)
            self._io.write_u1(self.connected)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MemberLevel(ReadWriteKaitaiStruct):
        """Sets one position's brightness; position 0 is the lamp itself, or the whole group with one brightness."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.MemberLevel, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = self._io.read_u1()
            self.position = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.MemberLevel, self)._write__seq(io)
            self._io.write_u1(self.level)
            self._io.write_u1(self.position)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MembersReply(ReadWriteKaitaiStruct):
        """Each DreamView member's connection, one byte per slot in group order; zero means not connected."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.MembersReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.connected = []
            for i in range(10):
                self.connected.append(self._io.read_u1())

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.connected)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.MembersReply, self)._write__seq(io)
            for i in range(len(self.connected)):
                pass
                self._io.write_u1(self.connected[i])

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.connected) != 10:
                raise kaitaistruct.ConsistencyError(u"connected", 10, len(self.connected))
            for i in range(len(self.connected)):
                pass

            self._dirty = False


    class ModeIndicator(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.ModeIndicator, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.ModeIndicator, self)._write__seq(io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Movement(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Movement, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.flags = H66a0.MovementFlags(self._io, self, self._root)
            self.flags._read()
            self.interval = self._io.read_u1()
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.flags._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.Movement, self)._write__seq(io)
            self.flags._write__seq(self._io)
            self._io.write_u1(self.interval)
            self._io.write_u1(self.speed)


        def _check(self):
            if self.flags._root != self._root:
                raise kaitaistruct.ConsistencyError(u"flags", self._root, self.flags._root)
            if self.flags._parent != self:
                raise kaitaistruct.ConsistencyError(u"flags", self, self.flags._parent)
            self._dirty = False


    class MovementFlags(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.MovementFlags, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_high = self._io.read_bits_int_be(3)
            self.enabled = self._io.read_bits_int_be(1) != 0
            self.unknown_middle = self._io.read_bits_int_be(1) != 0
            self.enter_exit_effect = self._io.read_bits_int_be(1) != 0
            self.direction = self._io.read_bits_int_be(2)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.MovementFlags, self)._write__seq(io)
            self._io.write_bits_int_be(3, self.unknown_high)
            self._io.write_bits_int_be(1, int(self.enabled))
            self._io.write_bits_int_be(1, int(self.unknown_middle))
            self._io.write_bits_int_be(1, int(self.enter_exit_effect))
            self._io.write_bits_int_be(2, self.direction)


        def _check(self):
            self._dirty = False


    class Multi(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(standard_commands.StandardCommands.MultiSub, self._io.read_u1())
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.static) or (self.sub == standard_commands.StandardCommands.MultiSub.video) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.scene)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H66a0.DiySelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H66a0.MusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H66a0.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H66a0.StaticCmd(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.video:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H66a0.FourStyleVideoSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            else:
                pass
                self.sub_body = self._io.read_bytes(16)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self.sub_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.MultiSub.music:
                pass
                self.sub_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self.sub_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.MultiSub.static:
                pass
                self.sub_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.MultiSub.video:
                pass
                self.sub_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.Multi, self)._write__seq(io)
            self._io.write_u1(int(self.sub))
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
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
            elif _on == standard_commands.StandardCommands.MultiSub.music:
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
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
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
            elif _on == standard_commands.StandardCommands.MultiSub.static:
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
            elif _on == standard_commands.StandardCommands.MultiSub.video:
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
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.static) or (self.sub == standard_commands.StandardCommands.MultiSub.video) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.scene)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, None, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == standard_commands.StandardCommands.MultiSub.music:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == standard_commands.StandardCommands.MultiSub.static:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == standard_commands.StandardCommands.MultiSub.video:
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


    class MusicBody(ReadWriteKaitaiStruct):
        """Music companion body (upload subtype 0x41). Preset bytes and the palette-relative layout are evidenced; the per-mode tail field names are reconstructed. A structurally valid alternative palette or tail does not qualify model-specific bounds, defaults, style, companion values or physical IC geometry.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.MusicBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(selectors.Selectors.MusicMode, self._io.read_u1())
            self.num_palette = self._io.read_u1()
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            _on = self.mode
            if _on == selectors.Selectors.MusicMode.bloom:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.BloomTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.day_and_night:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.DayAndNightTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.energetic:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.EnergeticTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.fountain:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.FountainTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.hopping:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.HoppingTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys_alternate:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.separation:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.SeparationTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.shiny:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.ShinyTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.sprawl:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H66a0.SprawlTail(_io__raw_tail, self, self._root)
                self.tail._read()
            else:
                pass
                self.tail = self._io.read_bytes(self.tail_len)
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/music_body/seq/4")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            _on = self.mode
            if _on == selectors.Selectors.MusicMode.bloom:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.day_and_night:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.energetic:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.fountain:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.hopping:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.piano_keys:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.piano_keys_alternate:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.separation:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.shiny:
                pass
                self.tail._fetch_instances()
            elif _on == selectors.Selectors.MusicMode.sprawl:
                pass
                self.tail._fetch_instances()
            else:
                pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.MusicBody, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            _on = self.mode
            if _on == selectors.Selectors.MusicMode.bloom:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.day_and_night:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.energetic:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.fountain:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.hopping:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.piano_keys:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.piano_keys_alternate:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.separation:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.shiny:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            elif _on == selectors.Selectors.MusicMode.sprawl:
                pass
                _io__raw_tail = KaitaiStream(BytesIO(bytearray(self.tail_len)))
                self._io.add_child_stream(_io__raw_tail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.tail_len))
                def handler(parent, _io__raw_tail=_io__raw_tail):
                    self._raw_tail = _io__raw_tail.to_byte_array()
                    if len(self._raw_tail) != self.tail_len:
                        raise kaitaistruct.ConsistencyError(u"raw(tail)", self.tail_len, len(self._raw_tail))
                    parent.write_bytes(self._raw_tail)
                _io__raw_tail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.tail._write__seq(_io__raw_tail)
            else:
                pass
                self._io.write_bytes(self.tail)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            _on = self.mode
            if _on == selectors.Selectors.MusicMode.bloom:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.day_and_night:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.energetic:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.fountain:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.hopping:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.piano_keys:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.piano_keys_alternate:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.separation:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.shiny:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == selectors.Selectors.MusicMode.sprawl:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            else:
                pass
                if len(self.tail) != self.tail_len:
                    raise kaitaistruct.ConsistencyError(u"tail", self.tail_len, len(self.tail))
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/music_body/seq/4")

            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = ((2 + self.num_palette * 3) + self.tail_len) + len(self.padding)
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size
        @property
        def tail_len(self):
            if hasattr(self, '_m_tail_len'):
                return self._m_tail_len

            self._m_tail_len = (9 if self.mode == selectors.Selectors.MusicMode.hopping else (5 if  ((self.mode == selectors.Selectors.MusicMode.piano_keys) or (self.mode == selectors.Selectors.MusicMode.piano_keys_alternate))  else (4 if self.mode == selectors.Selectors.MusicMode.fountain else (3 if self.mode == selectors.Selectors.MusicMode.separation else (3 if self.mode == selectors.Selectors.MusicMode.shiny else (3 if self.mode == selectors.Selectors.MusicMode.day_and_night else (2 if self.mode == selectors.Selectors.MusicMode.energetic else (2 if self.mode == selectors.Selectors.MusicMode.bloom else (1 if self.mode == selectors.Selectors.MusicMode.sprawl else 0)))))))))
            return getattr(self, '_m_tail_len', None)

        def _invalidate_tail_len(self):
            del self._m_tail_len

    class MusicSelector(ReadWriteKaitaiStruct):
        """Modes with an uploaded body report only the mode and sensitivity. The others add a style, and a colour when the fixed-colour flag is not zero.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(selectors.Selectors.MusicMode, self._io.read_u1())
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
            super(H66a0.MusicSelector, self)._write__seq(io)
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

            self._m_has_inline_style =  ((self.mode_id == selectors.Selectors.MusicMode.rhythm) or (self.mode_id == selectors.Selectors.MusicMode.spectrum) or (self.mode_id == selectors.Selectors.MusicMode.energetic) or (self.mode_id == selectors.Selectors.MusicMode.rolling) or (self.mode_id == selectors.Selectors.MusicMode.dynamic) or (self.mode_id == selectors.Selectors.MusicMode.soft)) 
            return getattr(self, '_m_has_inline_style', None)

        def _invalidate_has_inline_style(self):
            del self._m_has_inline_style

    class MusicUpload(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.MusicUpload, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._should_write_mode = False
            self.mode__enabled = True

        def _read(self):
            _on = self.mode
            if _on == H66a0.CameraMode.beat:
                pass
                self.body = H66a0.Camera(self._io, self, self._root)
                self.body._read()
            elif _on == H66a0.CameraMode.flowing_light:
                pass
                self.body = H66a0.Camera(self._io, self, self._root)
                self.body._read()
            elif _on == H66a0.CameraMode.painting:
                pass
                self.body = H66a0.Camera(self._io, self, self._root)
                self.body._read()
            elif _on == H66a0.CameraMode.splash:
                pass
                self.body = H66a0.Camera(self._io, self, self._root)
                self.body._read()
            elif _on == H66a0.CameraMode.spring:
                pass
                self.body = H66a0.Camera(self._io, self, self._root)
                self.body._read()
            elif _on == H66a0.CameraMode.windmill:
                pass
                self.body = H66a0.Camera(self._io, self, self._root)
                self.body._read()
            else:
                pass
                self.body = H66a0.MusicBody(self._io, self, self._root)
                self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.mode
            if _on == H66a0.CameraMode.beat:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CameraMode.flowing_light:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CameraMode.painting:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CameraMode.splash:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CameraMode.spring:
                pass
                self.body._fetch_instances()
            elif _on == H66a0.CameraMode.windmill:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()
            _ = self.mode
            if hasattr(self, '_m_mode'):
                pass



        def _write__seq(self, io=None):
            super(H66a0.MusicUpload, self)._write__seq(io)
            self._should_write_mode = self.mode__enabled
            _on = self.mode
            if _on == H66a0.CameraMode.beat:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                self.body._write__seq(self._io)
            elif _on == H66a0.CameraMode.flowing_light:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                self.body._write__seq(self._io)
            elif _on == H66a0.CameraMode.painting:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                self.body._write__seq(self._io)
            elif _on == H66a0.CameraMode.splash:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                self.body._write__seq(self._io)
            elif _on == H66a0.CameraMode.spring:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                self.body._write__seq(self._io)
            elif _on == H66a0.CameraMode.windmill:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                self.body._write__seq(self._io)
            else:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                self.body._write__seq(self._io)


        def _check(self):
            if self.mode__enabled:
                pass

            self._dirty = False

        @property
        def mode(self):
            if self._should_write_mode:
                self._write_mode()
            if hasattr(self, '_m_mode'):
                return self._m_mode

            if not self.mode__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(0)
            self._m_mode = KaitaiStream.resolve_enum(H66a0.CameraMode, self._io.read_u1())
            self._io.seek(_pos)
            return getattr(self, '_m_mode', None)

        @mode.setter
        def mode(self, v):
            self._dirty = True
            self._m_mode = v

        def _write_mode(self):
            self._should_write_mode = False
            _pos = self._io.pos()
            self._io.seek(0)
            self._io.write_u1(int(self._m_mode))
            self._io.seek(_pos)


    class Notify(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H66a0.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.byte_index_upload)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.StatusReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.LampReportsReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.AckReply(int(self.header), _io__raw_body, self, self._root)
                self.body._read()
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.header
            if _on == framing.Framing.Prefix.query:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.report:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.Notify, self)._write__seq(io)
            self._io.write_u1(int(self.header))
            _on = self.header
            if _on == framing.Framing.Prefix.query:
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
            elif _on == framing.Framing.Prefix.report:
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
            self._io.write_u1(self.checksum)


        def _check(self):
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.byte_index_upload)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, None, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.query:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.segment_count != self.segment_count:
                    raise kaitaistruct.ConsistencyError(u"body", self.segment_count, self.body.segment_count)
                if self.body.segment_group_size != self.segment_group_size:
                    raise kaitaistruct.ConsistencyError(u"body", self.segment_group_size, self.body.segment_group_size)
            elif _on == framing.Framing.Prefix.report:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.protocol != int(self.header):
                    raise kaitaistruct.ConsistencyError(u"body", int(self.header), self.body.protocol)
            self._dirty = False


    class PaintDiy(ReadWriteKaitaiStruct):
        """Painted DIY body (upload subtype 3)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PaintDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.effect = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.PaintEffect, self._io.read_u1())
            self.speed = self._io.read_u1()
            self.brightness = self._io.read_u1()
            self.background = shared_values.SharedValues.Rgb(self._io)
            self.background._read()
            self.num_groups = self._io.read_u1()
            self.groups = []
            for i in range(self.num_groups):
                _t_groups = H66a0.PaintGroup(self._io, self, self._root)
                try:
                    _t_groups._read()
                finally:
                    self.groups.append(_t_groups)

            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/paint_diy/seq/6")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.background._fetch_instances()
            for i in range(len(self.groups)):
                pass
                self.groups[i]._fetch_instances()

            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.PaintDiy, self)._write__seq(io)
            self._io.write_u1(int(self.effect))
            self._io.write_u1(self.speed)
            self._io.write_u1(self.brightness)
            self.background._write__seq(self._io)
            self._io.write_u1(self.num_groups)
            for i in range(len(self.groups)):
                pass
                self.groups[i]._write__seq(self._io)

            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.groups) != self.num_groups:
                raise kaitaistruct.ConsistencyError(u"groups", self.num_groups, len(self.groups))
            for i in range(len(self.groups)):
                pass
                if self.groups[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"groups", self._root, self.groups[i]._root)
                if self.groups[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"groups", self, self.groups[i]._parent)

            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/paint_diy/seq/6")

            self._dirty = False


    class PaintGroup(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PaintGroup, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_segment_indices = self._io.read_u1()
            self.fill = shared_values.SharedValues.Rgb(self._io)
            self.fill._read()
            self.segment_indices = []
            for i in range(self.num_segment_indices):
                self.segment_indices.append(self._io.read_u1())

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.fill._fetch_instances()
            for i in range(len(self.segment_indices)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.PaintGroup, self)._write__seq(io)
            self._io.write_u1(self.num_segment_indices)
            self.fill._write__seq(self._io)
            for i in range(len(self.segment_indices)):
                pass
                self._io.write_u1(self.segment_indices[i])



        def _check(self):
            if len(self.segment_indices) != self.num_segment_indices:
                raise kaitaistruct.ConsistencyError(u"segment_indices", self.num_segment_indices, len(self.segment_indices))
            for i in range(len(self.segment_indices)):
                pass

            self._dirty = False


    class PaletteDiy(ReadWriteKaitaiStruct):
        """Single-family (family != 0xff) and combined-family DIY bodies (upload subtype 4)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PaletteDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.DiyFamily, self._io.read_u1())
            _on = self.family
            if _on == effect_bodies.EffectBodies.DiyFamily.combined:
                pass
                self.body = H66a0.CombinedDiy(self._io, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.DiyFamily.strike:
                pass
                self.body = H66a0.StrikeDiy(self._io, self, self._root)
                self.body._read()
            else:
                pass
                self.body = H66a0.SingleDiy(self._io, self, self._root)
                self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.family
            if _on == effect_bodies.EffectBodies.DiyFamily.combined:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.DiyFamily.strike:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.PaletteDiy, self)._write__seq(io)
            self._io.write_u1(int(self.family))
            _on = self.family
            if _on == effect_bodies.EffectBodies.DiyFamily.combined:
                pass
                self.body._write__seq(self._io)
            elif _on == effect_bodies.EffectBodies.DiyFamily.strike:
                pass
                self.body._write__seq(self._io)
            else:
                pass
                self.body._write__seq(self._io)


        def _check(self):
            _on = self.family
            if _on == effect_bodies.EffectBodies.DiyFamily.combined:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == effect_bodies.EffectBodies.DiyFamily.strike:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class PartStatusReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PartStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.enabled = self._io.read_bits_int_be(1) != 0
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.PartStatusReply, self)._write__seq(io)
            self._io.write_bits_int_be(7, self.unknown_flags)
            self._io.write_bits_int_be(1, int(self.enabled))


        def _check(self):
            self._dirty = False


    class PhysicalIcCountReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PhysicalIcCountReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.count = self._io.read_s2be()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.PhysicalIcCountReply, self)._write__seq(io)
            self._io.write_s2be(self.count)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PianoKeysTail(ReadWriteKaitaiStruct):
        """Piano Keys tail; off_maximum = max(off_minimum, key_count / 2). Speed and off-minimum are reconstructed."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PianoKeysTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.gradient = self._io.read_u1()
            self.key_count = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.off_minimum = self._io.read_u1()
            self.off_maximum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.PianoKeysTail, self)._write__seq(io)
            self._io.write_u1(self.gradient)
            self._io.write_u1(self.key_count)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.off_minimum)
            self._io.write_u1(self.off_maximum)


        def _check(self):
            self._dirty = False


    class PowerCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.PowerCmd, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class PowerOnReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PowerOnReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_prefix = self._io.read_u1()
            self.state = KaitaiStream.resolve_enum(power_on.PowerOn.PowerOnState, self._io.read_u1())
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.PowerOnReply, self)._write__seq(io)
            self._io.write_u1(self.unknown_prefix)
            self._io.write_u1(int(self.state))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PowerReply(ReadWriteKaitaiStruct):
        """Only the first byte is power."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.PowerReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class QuantitySelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.QuantitySelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.quantity = self._io.read_u2be()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.QuantitySelection, self)._write__seq(io)
            self._io.write_u2be(self.quantity)


        def _check(self):
            self._dirty = False


    class Query(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Query, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview_module.DreamviewModule.Selector, self._io.read_u1())
            if not isinstance(self.setting, dreamview_module.DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, self._io, u"/types/query/seq/0")
            if self.setting == dreamview_module.DreamviewModule.Selector.switch:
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
            if self.setting == dreamview_module.DreamviewModule.Selector.switch:
                pass

            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.Query, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            if self.setting == dreamview_module.DreamviewModule.Selector.switch:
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
            if not isinstance(self.setting, dreamview_module.DreamviewModule.Selector):
                raise kaitaistruct.ValidationNotInEnumError(self.setting, None, u"/types/query/seq/0")
            if self.setting == dreamview_module.DreamviewModule.Selector.switch:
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


    class QueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.QueryBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(power_on.PowerOn.Request, self._io.read_u1())
            if not isinstance(self.selector, power_on.PowerOn.Request):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, self._io, u"/types/query_body/seq/0")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/query_body/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.QueryBody, self)._write__seq(io)
            self._io.write_u1(int(self.selector))
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.selector, power_on.PowerOn.Request):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, None, u"/types/query_body/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/query_body/seq/1")

            self._dirty = False


    class RandomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.RandomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.maximum = self._io.read_u1()
            self.minimum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.RandomSelection, self)._write__seq(io)
            self._io.write_u1(self.maximum)
            self._io.write_u1(self.minimum)


        def _check(self):
            self._dirty = False


    class RelativeBrightness(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.RelativeBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(2)
            if not self.selector == b"\x01\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x01\x04", self.selector, self._io, u"/types/relative_brightness/seq/0")
            self.edges = []
            for i in range(4):
                self.edges.append(self._io.read_u1())

            self.retained_edge_pair = self._io.read_bytes(2)
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.edges)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.RelativeBrightness, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            for i in range(len(self.edges)):
                pass
                self._io.write_u1(self.edges[i])

            self._io.write_bytes(self.retained_edge_pair)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.selector) != 2:
                raise kaitaistruct.ConsistencyError(u"selector", 2, len(self.selector))
            if not self.selector == b"\x01\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x01\x04", self.selector, None, u"/types/relative_brightness/seq/0")
            if len(self.edges) != 4:
                raise kaitaistruct.ConsistencyError(u"edges", 4, len(self.edges))
            for i in range(len(self.edges)):
                pass

            if len(self.retained_edge_pair) != 2:
                raise kaitaistruct.ConsistencyError(u"retained_edge_pair", 2, len(self.retained_edge_pair))
            self._dirty = False


    class RelativeBrightnessQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.RelativeBrightnessQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(1)
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, self._io, u"/types/relative_brightness_query/seq/0")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/relative_brightness_query/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.RelativeBrightnessQuery, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.selector) != 1:
                raise kaitaistruct.ConsistencyError(u"selector", 1, len(self.selector))
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, None, u"/types/relative_brightness_query/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/relative_brightness_query/seq/1")

            self._dirty = False


    class RelativeBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.RelativeBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(2)
            if not self.selector == b"\x01\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x01\x04", self.selector, self._io, u"/types/relative_brightness_reply/seq/0")
            self.edges = []
            for i in range(4):
                self.edges.append(self._io.read_u1())

            self.retained_edge_pair = self._io.read_bytes(2)
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.edges)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.RelativeBrightnessReply, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            for i in range(len(self.edges)):
                pass
                self._io.write_u1(self.edges[i])

            self._io.write_bytes(self.retained_edge_pair)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.selector) != 2:
                raise kaitaistruct.ConsistencyError(u"selector", 2, len(self.selector))
            if not self.selector == b"\x01\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x01\x04", self.selector, None, u"/types/relative_brightness_reply/seq/0")
            if len(self.edges) != 4:
                raise kaitaistruct.ConsistencyError(u"edges", 4, len(self.edges))
            for i in range(len(self.edges)):
                pass

            if len(self.retained_edge_pair) != 2:
                raise kaitaistruct.ConsistencyError(u"retained_edge_pair", 2, len(self.retained_edge_pair))
            self._dirty = False


    class Sample(ReadWriteKaitaiStruct):
        """Which part of the picture the members follow, and for what content."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Sample, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.area = KaitaiStream.resolve_enum(dreamview.Dreamview.SampleArea, self._io.read_u1())
            self.content = KaitaiStream.resolve_enum(dreamview.Dreamview.SampleContent, self._io.read_u1())
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.Sample, self)._write__seq(io)
            self._io.write_u1(int(self.area))
            self._io.write_u1(int(self.content))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SampleReply(ReadWriteKaitaiStruct):
        """Which part of the picture the members follow, and for what content."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SampleReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.area = KaitaiStream.resolve_enum(dreamview.Dreamview.SampleArea, self._io.read_u1())
            self.content = KaitaiStream.resolve_enum(dreamview.Dreamview.SampleContent, self._io.read_u1())
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.SampleReply, self)._write__seq(io)
            self._io.write_u1(int(self.area))
            self._io.write_u1(int(self.content))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SceneReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.SceneReply, self)._write__seq(io)
            self._io.write_u2le(self.scene_id)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SceneWithMusic(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SceneWithMusic, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self.music_code = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.SceneWithMusic, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self._io.write_u2le(self.music_code)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SegmentMask(ReadWriteKaitaiStruct):
        """Least-significant-bit-first selection of logical segments, little endian over every byte the body has left; a lamp with few segments leaves the high bytes zero.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SegmentMask, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.bits = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.SegmentMask, self)._write__seq(io)
            self._io.write_bytes(self.bits)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"bits", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SegmentPageReply(ReadWriteKaitaiStruct):
        """Brightness and colour by segment. A page can have more slots than segments;
        the unused bytes are kept but never read as segments.
        """
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H66a0.SegmentPageReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.group = self._io.read_u1()
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, self._io, u"/types/segment_page_reply/seq/0")
            if not self.group <= ((self.segment_count + self.group_size) - 1) // self.group_size:
                raise kaitaistruct.ValidationGreaterThanError(((self.segment_count + self.group_size) - 1) // self.group_size, self.group, self._io, u"/types/segment_page_reply/seq/0")
            self.segments = []
            for i in range(self.num_segments):
                _t_segments = H66a0.SegmentRecordReply(self._io, self, self._root)
                try:
                    _t_segments._read()
                finally:
                    self.segments.append(_t_segments)

            self.unused = []
            for i in range((4 - self.num_segments) * 4):
                self.unused.append(self._io.read_u1())

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.segments)):
                pass
                self.segments[i]._fetch_instances()

            for i in range(len(self.unused)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.SegmentPageReply, self)._write__seq(io)
            self._io.write_u1(self.group)
            for i in range(len(self.segments)):
                pass
                self.segments[i]._write__seq(self._io)

            for i in range(len(self.unused)):
                pass
                self._io.write_u1(self.unused[i])



        def _check(self):
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, None, u"/types/segment_page_reply/seq/0")
            if not self.group <= ((self.segment_count + self.group_size) - 1) // self.group_size:
                raise kaitaistruct.ValidationGreaterThanError(((self.segment_count + self.group_size) - 1) // self.group_size, self.group, None, u"/types/segment_page_reply/seq/0")
            if len(self.segments) != self.num_segments:
                raise kaitaistruct.ConsistencyError(u"segments", self.num_segments, len(self.segments))
            for i in range(len(self.segments)):
                pass
                if self.segments[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"segments", self._root, self.segments[i]._root)
                if self.segments[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"segments", self, self.segments[i]._parent)

            if len(self.unused) != (4 - self.num_segments) * 4:
                raise kaitaistruct.ConsistencyError(u"unused", (4 - self.num_segments) * 4, len(self.unused))
            for i in range(len(self.unused)):
                pass

            self._dirty = False

        @property
        def num_segments(self):
            """Meaningful record count, independent of unused wire slots and record values."""
            if hasattr(self, '_m_num_segments'):
                return self._m_num_segments

            self._m_num_segments = (self.group_size if self.group * self.group_size <= self.segment_count else self.segment_count - (self.group - 1) * self.group_size)
            return getattr(self, '_m_num_segments', None)

        def _invalidate_num_segments(self):
            del self._m_num_segments

    class SegmentQueryBody(ReadWriteKaitaiStruct):
        """Selects one of the model's segment reply groups."""
        def __init__(self, group_count, _io=None, _parent=None, _root=None):
            super(H66a0.SegmentQueryBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.group_count = group_count

        def _read(self):
            self.group = self._io.read_u1()
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, self._io, u"/types/segment_query_body/seq/0")
            if not self.group <= self.group_count:
                raise kaitaistruct.ValidationGreaterThanError(self.group_count, self.group, self._io, u"/types/segment_query_body/seq/0")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/segment_query_body/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.SegmentQueryBody, self)._write__seq(io)
            self._io.write_u1(self.group)
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, None, u"/types/segment_query_body/seq/0")
            if not self.group <= self.group_count:
                raise kaitaistruct.ValidationGreaterThanError(self.group_count, self.group, None, u"/types/segment_query_body/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/segment_query_body/seq/1")

            self._dirty = False


    class SegmentRecordReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SegmentRecordReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.brightness = self._io.read_u1()
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.colour._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.SegmentRecordReply, self)._write__seq(io)
            self._io.write_u1(self.brightness)
            self.colour._write__seq(self._io)


        def _check(self):
            self._dirty = False


    class SeparationTail(ReadWriteKaitaiStruct):
        """Separation tail; gradient speed depends on physical IC count."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SeparationTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.point = self._io.read_u1()
            self.gradient = self._io.read_u1()
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.SeparationTail, self)._write__seq(io)
            self._io.write_u1(self.point)
            self._io.write_u1(self.gradient)
            self._io.write_u1(self.speed)


        def _check(self):
            self._dirty = False


    class Setting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Setting, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(power_on.PowerOn.Request, self._io.read_u1())
            if not self.selector == power_on.PowerOn.Request.state:
                raise kaitaistruct.ValidationNotEqualError(power_on.PowerOn.Request.state, self.selector, self._io, u"/types/setting/seq/0")
            self.state = KaitaiStream.resolve_enum(power_on.PowerOn.PowerOnState, self._io.read_u1())
            if not isinstance(self.state, power_on.PowerOn.PowerOnState):
                raise kaitaistruct.ValidationNotInEnumError(self.state, self._io, u"/types/setting/seq/1")
            self.unknown_tail = self._io.read_bytes(15)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.Setting, self)._write__seq(io)
            self._io.write_u1(int(self.selector))
            self._io.write_u1(int(self.state))
            self._io.write_bytes(self.unknown_tail)


        def _check(self):
            if not self.selector == power_on.PowerOn.Request.state:
                raise kaitaistruct.ValidationNotEqualError(power_on.PowerOn.Request.state, self.selector, None, u"/types/setting/seq/0")
            if not isinstance(self.state, power_on.PowerOn.PowerOnState):
                raise kaitaistruct.ValidationNotInEnumError(self.state, None, u"/types/setting/seq/1")
            if len(self.unknown_tail) != 15:
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 15, len(self.unknown_tail))
            self._dirty = False


    class ShinyTail(ReadWriteKaitaiStruct):
        """Shiny tail: minimum brightness, maximum brightness and speed (speed reconstructed)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.ShinyTail, self).__init__(_io)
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
            super(H66a0.ShinyTail, self)._write__seq(io)
            self._io.write_u1(self.minimum_brightness)
            self._io.write_u1(self.maximum_brightness)
            self._io.write_u1(self.speed)


        def _check(self):
            self._dirty = False


    class SingleDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SingleDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.variant = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.len_palette = self._io.read_u1()
            _ = self.len_palette
            if not _ % 3 == 0:
                raise kaitaistruct.ValidationExprError(self.len_palette, self._io, u"/types/single_diy/seq/2")
            self._raw_palette = self._io.read_bytes(self.len_palette)
            _io__raw_palette = KaitaiStream(BytesIO(self._raw_palette))
            self.palette = H66a0.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/single_diy/seq/4")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.SingleDiy, self)._write__seq(io)
            self._io.write_u1(self.variant)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.len_palette)
            _io__raw_palette = KaitaiStream(BytesIO(bytearray(self.len_palette)))
            self._io.add_child_stream(_io__raw_palette)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_palette))
            def handler(parent, _io__raw_palette=_io__raw_palette):
                self._raw_palette = _io__raw_palette.to_byte_array()
                if len(self._raw_palette) != self.len_palette:
                    raise kaitaistruct.ConsistencyError(u"raw(palette)", self.len_palette, len(self._raw_palette))
                parent.write_bytes(self._raw_palette)
            _io__raw_palette.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.palette._write__seq(_io__raw_palette)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            _ = self.len_palette
            if not _ % 3 == 0:
                raise kaitaistruct.ValidationExprError(self.len_palette, None, u"/types/single_diy/seq/2")
            if self.palette._root != self._root:
                raise kaitaistruct.ConsistencyError(u"palette", self._root, self.palette._root)
            if self.palette._parent != self:
                raise kaitaistruct.ConsistencyError(u"palette", self, self.palette._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/single_diy/seq/4")

            self._dirty = False


    class Sound(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Sound, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.softness = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.Sound, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(self.softness)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SoundReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SoundReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.softness = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.SoundReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(self.softness)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SprawlTail(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SprawlTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.start_point = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.MusicStartPoint, self._io.read_u1())
            if not isinstance(self.start_point, effect_bodies.EffectBodies.MusicStartPoint):
                raise kaitaistruct.ValidationNotInEnumError(self.start_point, self._io, u"/types/sprawl_tail/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.SprawlTail, self)._write__seq(io)
            self._io.write_u1(int(self.start_point))


        def _check(self):
            if not isinstance(self.start_point, effect_bodies.EffectBodies.MusicStartPoint):
                raise kaitaistruct.ValidationNotInEnumError(self.start_point, None, u"/types/sprawl_tail/seq/0")
            self._dirty = False


    class StandardStatusFlagReply(ReadWriteKaitaiStruct):
        """Only the first byte is the value."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.StandardStatusFlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.StandardStatusFlagReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StaticBrightness(ReadWriteKaitaiStruct):
        """Segment-relative brightness, not the level of a white colour-temperature mode. It compounds with master brightness.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.StaticBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self._raw_mask = self._io.read_bytes_full()
            _io__raw_mask = KaitaiStream(BytesIO(self._raw_mask))
            self.mask = H66a0.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.StaticBrightness, self)._write__seq(io)
            self._io.write_u1(self.percent)
            _io__raw_mask = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
            self._io.add_child_stream(_io__raw_mask)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
            def handler(parent, _io__raw_mask=_io__raw_mask):
                self._raw_mask = _io__raw_mask.to_byte_array()
                parent.write_bytes(self._raw_mask)
                if not parent.is_eof():
                    raise kaitaistruct.ConsistencyError(u"raw(mask)", 0, parent.size() - parent.pos())
            _io__raw_mask.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.mask._write__seq(_io__raw_mask)


        def _check(self):
            if self.mask._root != self._root:
                raise kaitaistruct.ConsistencyError(u"mask", self._root, self.mask._root)
            if self.mask._parent != self:
                raise kaitaistruct.ConsistencyError(u"mask", self, self.mask._parent)
            self._dirty = False


    class StaticCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.StaticCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.static_sub = KaitaiStream.resolve_enum(standard_commands.StandardCommands.StaticSub, self._io.read_u1())
            if not  ((self.static_sub == standard_commands.StandardCommands.StaticSub.colour) or (self.static_sub == standard_commands.StandardCommands.StaticSub.brightness)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.static_sub, self._io, u"/types/static_cmd/seq/0")
            _on = self.static_sub
            if _on == standard_commands.StandardCommands.StaticSub.brightness:
                pass
                self._raw_static_body = self._io.read_bytes(15)
                _io__raw_static_body = KaitaiStream(BytesIO(self._raw_static_body))
                self.static_body = H66a0.StaticBrightness(_io__raw_static_body, self, self._root)
                self.static_body._read()
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                self._raw_static_body = self._io.read_bytes(15)
                _io__raw_static_body = KaitaiStream(BytesIO(self._raw_static_body))
                self.static_body = H66a0.StaticColour(_io__raw_static_body, self, self._root)
                self.static_body._read()
            else:
                pass
                self.static_body = self._io.read_bytes(15)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.static_sub
            if _on == standard_commands.StandardCommands.StaticSub.brightness:
                pass
                self.static_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                self.static_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.StaticCmd, self)._write__seq(io)
            self._io.write_u1(int(self.static_sub))
            _on = self.static_sub
            if _on == standard_commands.StandardCommands.StaticSub.brightness:
                pass
                _io__raw_static_body = KaitaiStream(BytesIO(bytearray(15)))
                self._io.add_child_stream(_io__raw_static_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (15))
                def handler(parent, _io__raw_static_body=_io__raw_static_body):
                    self._raw_static_body = _io__raw_static_body.to_byte_array()
                    if len(self._raw_static_body) != 15:
                        raise kaitaistruct.ConsistencyError(u"raw(static_body)", 15, len(self._raw_static_body))
                    parent.write_bytes(self._raw_static_body)
                _io__raw_static_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.static_body._write__seq(_io__raw_static_body)
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                _io__raw_static_body = KaitaiStream(BytesIO(bytearray(15)))
                self._io.add_child_stream(_io__raw_static_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (15))
                def handler(parent, _io__raw_static_body=_io__raw_static_body):
                    self._raw_static_body = _io__raw_static_body.to_byte_array()
                    if len(self._raw_static_body) != 15:
                        raise kaitaistruct.ConsistencyError(u"raw(static_body)", 15, len(self._raw_static_body))
                    parent.write_bytes(self._raw_static_body)
                _io__raw_static_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.static_body._write__seq(_io__raw_static_body)
            else:
                pass
                self._io.write_bytes(self.static_body)


        def _check(self):
            if not  ((self.static_sub == standard_commands.StandardCommands.StaticSub.colour) or (self.static_sub == standard_commands.StandardCommands.StaticSub.brightness)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.static_sub, None, u"/types/static_cmd/seq/0")
            _on = self.static_sub
            if _on == standard_commands.StandardCommands.StaticSub.brightness:
                pass
                if self.static_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"static_body", self._root, self.static_body._root)
                if self.static_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"static_body", self, self.static_body._parent)
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                if self.static_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"static_body", self._root, self.static_body._root)
                if self.static_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"static_body", self, self.static_body._parent)
            else:
                pass
                if len(self.static_body) != 15:
                    raise kaitaistruct.ConsistencyError(u"static_body", 15, len(self.static_body))
            self._dirty = False


    class StaticColour(ReadWriteKaitaiStruct):
        """A Kelvin write carries constant white as its direct RGB; the device stores the preview colour as the rendered companion.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.StaticColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb_direct = shared_values.SharedValues.Rgb(self._io)
            self.rgb_direct._read()
            self.kelvin = self._io.read_u2be()
            self.rgb_preview = shared_values.SharedValues.Rgb(self._io)
            self.rgb_preview._read()
            self._raw_mask = self._io.read_bytes_full()
            _io__raw_mask = KaitaiStream(BytesIO(self._raw_mask))
            self.mask = H66a0.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.StaticColour, self)._write__seq(io)
            self.rgb_direct._write__seq(self._io)
            self._io.write_u2be(self.kelvin)
            self.rgb_preview._write__seq(self._io)
            _io__raw_mask = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
            self._io.add_child_stream(_io__raw_mask)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
            def handler(parent, _io__raw_mask=_io__raw_mask):
                self._raw_mask = _io__raw_mask.to_byte_array()
                parent.write_bytes(self._raw_mask)
                if not parent.is_eof():
                    raise kaitaistruct.ConsistencyError(u"raw(mask)", 0, parent.size() - parent.pos())
            _io__raw_mask.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.mask._write__seq(_io__raw_mask)


        def _check(self):
            if self.mask._root != self._root:
                raise kaitaistruct.ConsistencyError(u"mask", self._root, self.mask._root)
            if self.mask._parent != self:
                raise kaitaistruct.ConsistencyError(u"mask", self, self.mask._parent)
            self._dirty = False


    class StaticReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.StaticReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = self._io.read_u1()
            self.kelvin = self._io.read_s2be()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.StaticReply, self)._write__seq(io)
            self._io.write_u1(self.sub)
            self._io.write_s2be(self.kelvin)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StatusQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.dreamview_module) or (self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.camera_status) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.wifi_firmware) or (self.domain == standard_queries.StandardQueries.Domain.physical_ic_count) or (self.domain == standard_queries.StandardQueries.Domain.power_on_behaviour) or (self.domain == standard_queries.StandardQueries.Domain.relative_brightness) or (self.domain == standard_queries.StandardQueries.Domain.display_setting) or (self.domain == standard_queries.StandardQueries.Domain.gradual) or (self.domain == standard_queries.StandardQueries.Domain.strip_direction) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.wifi_hardware)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.ColourModeQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.display_setting:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.DisplaySettingQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.Query(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.HardwareQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.QueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.relative_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.RelativeBrightnessQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.SegmentQueryBody(4, _io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.display_setting:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.power_on_behaviour:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.relative_brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H66a0.StatusQuery, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.colour_mode:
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
            elif _on == standard_queries.StandardQueries.Domain.display_setting:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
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
            elif _on == standard_queries.StandardQueries.Domain.hardware:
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
            elif _on == standard_queries.StandardQueries.Domain.power_on_behaviour:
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
            elif _on == standard_queries.StandardQueries.Domain.relative_brightness:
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
            elif _on == standard_queries.StandardQueries.Domain.segments:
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
            if not  ((self.domain == standard_queries.StandardQueries.Domain.dreamview_module) or (self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.camera_status) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.wifi_firmware) or (self.domain == standard_queries.StandardQueries.Domain.physical_ic_count) or (self.domain == standard_queries.StandardQueries.Domain.power_on_behaviour) or (self.domain == standard_queries.StandardQueries.Domain.relative_brightness) or (self.domain == standard_queries.StandardQueries.Domain.display_setting) or (self.domain == standard_queries.StandardQueries.Domain.gradual) or (self.domain == standard_queries.StandardQueries.Domain.strip_direction) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.wifi_hardware)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.display_setting:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.power_on_behaviour:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.relative_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.group_count != 4:
                    raise kaitaistruct.ConsistencyError(u"body", 4, self.body.group_count)
            else:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class StatusReply(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H66a0.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.dreamview_module) or (self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.camera_status) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.wifi_firmware) or (self.domain == standard_status.StandardStatus.Domain.physical_ic_count) or (self.domain == standard_status.StandardStatus.Domain.power_on_behaviour) or (self.domain == standard_status.StandardStatus.Domain.relative_brightness) or (self.domain == standard_status.StandardStatus.Domain.display_setting) or (self.domain == standard_status.StandardStatus.Domain.gradual) or (self.domain == standard_status.StandardStatus.Domain.strip_direction) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.wifi_hardware)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.camera_status:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.CameraReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.ColourMode(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.display_setting:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.DisplaySettingState(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.DreamviewModuleReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.StandardStatusFlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.HardwareVersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.physical_ic_count:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.PhysicalIcCountReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.PowerOnReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.relative_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.RelativeBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.SegmentPageReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.strip_direction:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.InstallationDiagram(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.wifi_firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.wifi_hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.camera_status:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.display_setting:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.physical_ic_count:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.power_on_behaviour:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.relative_brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.strip_direction:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.wifi_firmware:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.wifi_hardware:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.StatusReply, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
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
            elif _on == standard_status.StandardStatus.Domain.camera_status:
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
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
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
            elif _on == standard_status.StandardStatus.Domain.display_setting:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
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
            elif _on == standard_status.StandardStatus.Domain.firmware:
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
            elif _on == standard_status.StandardStatus.Domain.gradual:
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
            elif _on == standard_status.StandardStatus.Domain.hardware:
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
            elif _on == standard_status.StandardStatus.Domain.physical_ic_count:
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
            elif _on == standard_status.StandardStatus.Domain.power:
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
            elif _on == standard_status.StandardStatus.Domain.power_on_behaviour:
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
            elif _on == standard_status.StandardStatus.Domain.relative_brightness:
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
            elif _on == standard_status.StandardStatus.Domain.segments:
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
            elif _on == standard_status.StandardStatus.Domain.strip_direction:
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
            elif _on == standard_status.StandardStatus.Domain.wifi_firmware:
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
            elif _on == standard_status.StandardStatus.Domain.wifi_hardware:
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


        def _check(self):
            if not  ((self.domain == standard_status.StandardStatus.Domain.dreamview_module) or (self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.camera_status) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.wifi_firmware) or (self.domain == standard_status.StandardStatus.Domain.physical_ic_count) or (self.domain == standard_status.StandardStatus.Domain.power_on_behaviour) or (self.domain == standard_status.StandardStatus.Domain.relative_brightness) or (self.domain == standard_status.StandardStatus.Domain.display_setting) or (self.domain == standard_status.StandardStatus.Domain.gradual) or (self.domain == standard_status.StandardStatus.Domain.strip_direction) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.wifi_hardware)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.camera_status:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.display_setting:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.physical_ic_count:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.power_on_behaviour:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.relative_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.segment_count != self.segment_count:
                    raise kaitaistruct.ConsistencyError(u"body", self.segment_count, self.body.segment_count)
                if self.body.group_size != self.segment_group_size:
                    raise kaitaistruct.ConsistencyError(u"body", self.segment_group_size, self.body.group_size)
            elif _on == standard_status.StandardStatus.Domain.strip_direction:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.wifi_firmware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.wifi_hardware:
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


    class StrikeDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.StrikeDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.speed = self._io.read_u1()
            if not self.speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.speed, self._io, u"/types/strike_diy/seq/0")
            self.len_palette = self._io.read_u1()
            _ = self.len_palette
            if not  ((_ % 3 == 0) and (_ <= 24)) :
                raise kaitaistruct.ValidationExprError(self.len_palette, self._io, u"/types/strike_diy/seq/1")
            self._raw_palette = self._io.read_bytes(self.len_palette)
            _io__raw_palette = KaitaiStream(BytesIO(self._raw_palette))
            self.palette = H66a0.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.parameter_min = self._io.read_u1()
            if not self.parameter_min == 20:
                raise kaitaistruct.ValidationNotEqualError(20, self.parameter_min, self._io, u"/types/strike_diy/seq/3")
            self.parameter_max = self._io.read_u1()
            if not self.parameter_max == 80:
                raise kaitaistruct.ValidationNotEqualError(80, self.parameter_max, self._io, u"/types/strike_diy/seq/4")
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/strike_diy/seq/5")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H66a0.StrikeDiy, self)._write__seq(io)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.len_palette)
            _io__raw_palette = KaitaiStream(BytesIO(bytearray(self.len_palette)))
            self._io.add_child_stream(_io__raw_palette)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_palette))
            def handler(parent, _io__raw_palette=_io__raw_palette):
                self._raw_palette = _io__raw_palette.to_byte_array()
                if len(self._raw_palette) != self.len_palette:
                    raise kaitaistruct.ConsistencyError(u"raw(palette)", self.len_palette, len(self._raw_palette))
                parent.write_bytes(self._raw_palette)
            _io__raw_palette.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.palette._write__seq(_io__raw_palette)
            self._io.write_u1(self.parameter_min)
            self._io.write_u1(self.parameter_max)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.speed, None, u"/types/strike_diy/seq/0")
            _ = self.len_palette
            if not  ((_ % 3 == 0) and (_ <= 24)) :
                raise kaitaistruct.ValidationExprError(self.len_palette, None, u"/types/strike_diy/seq/1")
            if self.palette._root != self._root:
                raise kaitaistruct.ConsistencyError(u"palette", self._root, self.palette._root)
            if self.palette._parent != self:
                raise kaitaistruct.ConsistencyError(u"palette", self, self.palette._parent)
            if not self.parameter_min == 20:
                raise kaitaistruct.ValidationNotEqualError(20, self.parameter_min, None, u"/types/strike_diy/seq/3")
            if not self.parameter_max == 80:
                raise kaitaistruct.ValidationNotEqualError(80, self.parameter_max, None, u"/types/strike_diy/seq/4")
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/strike_diy/seq/5")

            self._dirty = False


    class SwitchWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.SwitchWrite, self).__init__(_io)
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
            super(H66a0.SwitchWrite, self)._write__seq(io)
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


    class UnknownSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.UnknownSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.parameters = self._io.read_bytes(2)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.UnknownSelection, self)._write__seq(io)
            self._io.write_bytes(self.parameters)


        def _check(self):
            if len(self.parameters) != 2:
                raise kaitaistruct.ConsistencyError(u"parameters", 2, len(self.parameters))
            self._dirty = False


    class UploadBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.paint_diy) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_diy) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.layered_effect)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.LayeredEffect(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.MusicUpload(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.paint_diy:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.PaintDiy(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.PaletteDiy(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.paint_diy:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H66a0.UploadBody, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_u1(int(self.subtype))
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.paint_diy:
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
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
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.paint_diy) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_diy) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.layered_effect)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, None, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == effect_bodies.EffectBodies.UploadSubtype.paint_diy:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class VersionReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.VersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.text_bytes = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.VersionReply, self)._write__seq(io)
            self._io.write_bytes(self.text_bytes)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"text_bytes", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class VideoState(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.VideoState, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.source = self._io.read_s1()
            self.raw_picture_style = self._io.read_s1()
            self.saturation = self._io.read_s1()
            self.sound_effects = self._io.read_s1()
            self.unknown_fixed = self._io.read_u1()
            self.softness = self._io.read_s1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H66a0.VideoState, self)._write__seq(io)
            self._io.write_s1(self.source)
            self._io.write_s1(self.raw_picture_style)
            self._io.write_s1(self.saturation)
            self._io.write_s1(self.sound_effects)
            self._io.write_u1(self.unknown_fixed)
            self._io.write_s1(self.softness)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def picture_style(self):
            if hasattr(self, '_m_picture_style'):
                return self._m_picture_style

            self._m_picture_style = (8 if self.raw_picture_style < 8 else (11 if self.raw_picture_style > 11 else self.raw_picture_style))
            return getattr(self, '_m_picture_style', None)

        def _invalidate_picture_style(self):
            del self._m_picture_style

    class Write(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.Write, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/write/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.byte_index_upload:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = upload.Upload.FrameBody(_io__raw_body)
                self.body._read()
            elif _on == framing.Framing.Prefix.command:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H66a0.StatusQuery(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(18)
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.header
            if _on == framing.Framing.Prefix.byte_index_upload:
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
            super(H66a0.Write, self)._write__seq(io)
            self._io.write_u1(int(self.header))
            _on = self.header
            if _on == framing.Framing.Prefix.byte_index_upload:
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
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, None, u"/types/write/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.byte_index_upload:
                pass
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


    class ZeroBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H66a0.ZeroBody, self).__init__(_io)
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
            super(H66a0.ZeroBody, self)._write__seq(io)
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




H66a0.RelativeBrightness.selector = b'\x01\x04'
H66a0.RelativeBrightnessReply.selector = b'\x01\x04'
H66a0.SwitchWrite.group_id = b'\x01'
H66a0.FourStyleVideoSelector.unknown_fixed = b'\x02'
H66a0.Setting.unknown_tail = bytes(15)
H66a0.Query.fixed_group_id = b'\x01'
H66a0.RelativeBrightnessQuery.selector = b'\x01'
H66a0.HardwareQueryBody.selector = b'\x03'
H66a0.CameraBeat.prefix = b'\x01'
H66a0.HardwareVersionReply.prefix = b'\x03'

H66a0.CameraMode.body = H66a0.Camera
H66a0.Camera.layouts = {
    H66a0.CameraMode.splash: (H66a0.Empty, {}, 0),
    H66a0.CameraMode.spring: (H66a0.Empty, {}, 0),
    H66a0.CameraMode.painting: (H66a0.CameraPainting, {'colour_change': H66a0.ColourChange}, 1),
    H66a0.CameraMode.beat: (H66a0.CameraBeat, {'direction': H66a0.BeatDirection}, 2),
    H66a0.CameraMode.windmill: (H66a0.Empty, {}, 0),
    H66a0.CameraMode.flowing_light: (H66a0.CameraDirection, {'direction': H66a0.FlowDirection}, 1),
}
