# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import camera_controls
from . import dreamview
from . import early_commands
from . import early_upload
from . import effect_bodies
from . import framing
from . import lamp_reports
from . import selectors
from . import shared_values
from . import standard_commands
from . import standard_queries
from . import standard_status
from . import upload
from . import video_settings


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H6199(ReadWriteKaitaiStruct):
    """A TV backlight that uses a camera to match the colours on screen."""
    def __init__(self, _io=None, _parent=None, _root=None):
        super(H6199, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(H6199, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class AckReply(ReadWriteKaitaiStruct):
        def __init__(self, protocol, _io=None, _parent=None, _root=None):
            super(H6199.AckReply, self).__init__(_io)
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
            super(H6199.AckReply, self)._write__seq(io)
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
            super(H6199.AppliedArea, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.width_tenths = self._io.read_bits_int_be(4)
            self.start_tenths = self._io.read_bits_int_be(4)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.AppliedArea, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.width_tenths)
            self._io.write_bits_int_be(4, self.start_tenths)


        def _check(self):
            self._dirty = False


    class BlackBorderReply(ReadWriteKaitaiStruct):
        """Whether picture borders are ignored. The reply's preceding length byte is not used to locate this value; an invalid boolean cannot confirm a setting.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.BlackBorderReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.BlackBorderReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class BlankScreen(ReadWriteKaitaiStruct):
        """Whether a blank screen turns the strip off, how blank is detected, and each detection's delay."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.BlankScreen, self).__init__(_io)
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
            super(H6199.BlankScreen, self)._write__seq(io)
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
            super(H6199.BlankScreenReply, self).__init__(_io)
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
            super(H6199.BlankScreenReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(int(self.detection))
            self._io.write_u2le(self.low_brightness_seconds)
            self._io.write_u2le(self.same_tone_seconds)


        def _check(self):
            self._dirty = False


    class BrightnessBlock(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.BrightnessBlock, self).__init__(_io)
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
            super(H6199.BrightnessBlock, self)._write__seq(io)
            self._io.write_u1(self.scope_start)
            self._io.write_u1(self.scope_end)
            self._io.write_u1(int(self.order))
            self._io.write_u1(self.speed)
            self._io.write_u1(self.brightest_retention)
            self._io.write_u1(self.darkest_retention)


        def _check(self):
            self._dirty = False


    class BrightnessRegister(ReadWriteKaitaiStruct):
        """A register the lamp scales to its own range, not a percentage."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.BrightnessRegister, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.register = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes(self.tail_size)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.BrightnessRegister, self)._write__seq(io)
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

    class BrightnessReply(ReadWriteKaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.BrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class CalibrationReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.CalibrationReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.calibrated = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.CalibrationReply, self)._write__seq(io)
            self._io.write_u1(self.calibrated)


        def _check(self):
            self._dirty = False


    class CameraReply(ReadWriteKaitaiStruct):
        """Whether the camera is connected and one the lamp can use. Only healthy has been seen on a lamp."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.CameraReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.status = KaitaiStream.resolve_enum(camera_controls.CameraControls.CameraStatus, self._io.read_u1())
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.CameraReply, self)._write__seq(io)
            self._io.write_u1(int(self.status))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class ColourCalibrationReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ColourCalibrationReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.levels = []
            i = 0
            while not self._io.is_eof():
                self.levels.append(self._io.read_u1())
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.levels)):
                pass



        def _write__seq(self, io=None):
            super(H6199.ColourCalibrationReply, self)._write__seq(io)
            for i in range(len(self.levels)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"levels", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.levels[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"levels", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.levels)):
                pass

            self._dirty = False


    class ColourModeQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ColourModeQueryBody, self).__init__(_io)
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
            super(H6199.ColourModeQueryBody, self)._write__seq(io)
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


    class ColourModeReply(ReadWriteKaitaiStruct):
        """The modes this lamp reports. Any other mode is left opaque."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ColourModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(standard_status.StandardStatus.ColourMode, self._io.read_u1())
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.early_music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.MusicReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.early_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.StaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.MusicReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.scene_groups:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.GroupSceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.StaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.video:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6199.VideoReply(_io__raw_mode_body, self, self._root)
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
            elif _on == standard_status.StandardStatus.ColourMode.early_music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.early_static:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.scene_groups:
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
            super(H6199.ColourModeReply, self)._write__seq(io)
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
            elif _on == standard_status.StandardStatus.ColourMode.early_music:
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
            elif _on == standard_status.StandardStatus.ColourMode.early_static:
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
            elif _on == standard_status.StandardStatus.ColourMode.scene_groups:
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
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == standard_status.StandardStatus.ColourMode.early_music:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == standard_status.StandardStatus.ColourMode.early_static:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == standard_status.StandardStatus.ColourMode.music:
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
            elif _on == standard_status.StandardStatus.ColourMode.scene_groups:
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


    class ColourSegmentPageReply(ReadWriteKaitaiStruct):
        """RGB records without brightness, answering the colour segment query. Records past the
        model's segment count and any trailing octets are retained, never interpreted.
        """
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H6199.ColourSegmentPageReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.group = self._io.read_u1()
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, self._io, u"/types/colour_segment_page_reply/seq/0")
            if not self.group <= ((self.segment_count + self.group_size) - 1) // self.group_size:
                raise kaitaistruct.ValidationGreaterThanError(((self.segment_count + self.group_size) - 1) // self.group_size, self.group, self._io, u"/types/colour_segment_page_reply/seq/0")
            self.colours = []
            for i in range(self.num_colours):
                _t_colours = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_colours._read()
                finally:
                    self.colours.append(_t_colours)

            self.unused = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H6199.ColourSegmentPageReply, self)._write__seq(io)
            self._io.write_u1(self.group)
            for i in range(len(self.colours)):
                pass
                self.colours[i]._write__seq(self._io)

            self._io.write_bytes(self.unused)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unused", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, None, u"/types/colour_segment_page_reply/seq/0")
            if not self.group <= ((self.segment_count + self.group_size) - 1) // self.group_size:
                raise kaitaistruct.ValidationGreaterThanError(((self.segment_count + self.group_size) - 1) // self.group_size, self.group, None, u"/types/colour_segment_page_reply/seq/0")
            if len(self.colours) != self.num_colours:
                raise kaitaistruct.ConsistencyError(u"colours", self.num_colours, len(self.colours))
            for i in range(len(self.colours)):
                pass

            self._dirty = False

        @property
        def num_colours(self):
            """Meaningful record count on this page."""
            if hasattr(self, '_m_num_colours'):
                return self._m_num_colours

            self._m_num_colours = (self.group_size if self.group * self.group_size <= self.segment_count else self.segment_count - (self.group - 1) * self.group_size)
            return getattr(self, '_m_num_colours', None)

        def _invalidate_num_colours(self):
            del self._m_num_colours

    class CombinedDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.CombinedDiy, self).__init__(_io)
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
            self.palette = H6199.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.seqlen = self._io.read_u1()
            _ = self.seqlen
            if not _ % 2 == 0:
                raise kaitaistruct.ValidationExprError(self.seqlen, self._io, u"/types/combined_diy/seq/4")
            self.pairs = []
            for i in range(self.seqlen // 2):
                _t_pairs = H6199.FamilyVariant(self._io, self, self._root)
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
            super(H6199.CombinedDiy, self)._write__seq(io)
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


    class CommandWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(standard_commands.StandardCommands.CommandOp, self._io.read_u1())
            if not  ((self.opcode == standard_commands.StandardCommands.CommandOp.power) or (self.opcode == standard_commands.StandardCommands.CommandOp.brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.multi) or (self.opcode == standard_commands.StandardCommands.CommandOp.display_setting) or (self.opcode == standard_commands.StandardCommands.CommandOp.relative_brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.strip_direction) or (self.opcode == standard_commands.StandardCommands.CommandOp.camera_position) or (self.opcode == standard_commands.StandardCommands.CommandOp.gradual) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_members) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_saturation) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_sample) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_sound) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.BrightnessRegister(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.camera_position:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ControlValue(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.display_setting:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.DisplaySetting(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.Flag(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.MemberLevel(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_members:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.MemberConnection(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ModuleState(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sample:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.Sample(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_saturation:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.Flag(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sound:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.Sound(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ControlValue(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.PowerCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.relative_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.RelativeBrightness(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.strip_direction:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ControlValue(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.camera_position:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.display_setting:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_members:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sample:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_saturation:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sound:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.gradual:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.relative_brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.strip_direction:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.CommandWrite, self)._write__seq(io)
            self._io.write_u1(int(self.opcode))
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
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
            elif _on == standard_commands.StandardCommands.CommandOp.camera_position:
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
            elif _on == standard_commands.StandardCommands.CommandOp.display_setting:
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
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview:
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
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_brightness:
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
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_members:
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
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_module:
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
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sample:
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
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_saturation:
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
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sound:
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
            elif _on == standard_commands.StandardCommands.CommandOp.gradual:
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
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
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
            elif _on == standard_commands.StandardCommands.CommandOp.power:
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
            elif _on == standard_commands.StandardCommands.CommandOp.relative_brightness:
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
            elif _on == standard_commands.StandardCommands.CommandOp.strip_direction:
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
            if not  ((self.opcode == standard_commands.StandardCommands.CommandOp.power) or (self.opcode == standard_commands.StandardCommands.CommandOp.brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.multi) or (self.opcode == standard_commands.StandardCommands.CommandOp.display_setting) or (self.opcode == standard_commands.StandardCommands.CommandOp.relative_brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.strip_direction) or (self.opcode == standard_commands.StandardCommands.CommandOp.camera_position) or (self.opcode == standard_commands.StandardCommands.CommandOp.gradual) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_members) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_saturation) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_sample) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_sound) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, None, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.camera_position:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.display_setting:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_members:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_module:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sample:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_saturation:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_sound:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.gradual:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.relative_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.strip_direction:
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
            super(H6199.ConnectionsReply, self).__init__(_io)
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
            super(H6199.ConnectionsReply, self)._write__seq(io)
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


    class ControlValue(ReadWriteKaitaiStruct):
        """Strip direction clockwise (0) or anticlockwise (1); camera at the top (0) or bottom (1); gradient off (0) or on (1)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ControlValue, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.ControlValue, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class ControlValueReply(ReadWriteKaitaiStruct):
        """Strip direction clockwise (0) or anticlockwise (1); camera at the top (0) or bottom (1); gradient off (0) or on (1)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ControlValueReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.ControlValueReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class CustomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.CustomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.piece_ics = self._io.read_u1()
            self.gap_ics = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.CustomSelection, self)._write__seq(io)
            self._io.write_u1(self.piece_ics)
            self._io.write_u1(self.gap_ics)


        def _check(self):
            self._dirty = False


    class DetailReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.DetailReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(lamp_reports.LampReports.DetailKind, self._io.read_u1())
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.LightStatusReply(_io__raw_body, self, self._root)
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
            super(H6199.DetailReply, self)._write__seq(io)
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
            super(H6199.DisplaySetting, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(video_settings.VideoSettings.DisplaySettingId, self._io.read_u1())
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance) or (self.setting == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, self._io, u"/types/display_setting/seq/0")
            self.len = self._io.read_u1()
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.BlankScreen(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.WhiteBalance(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.WholeRelativeBrightness(_io__raw_payload, self, self._root)
                self.payload._read()
            else:
                pass
                self.payload = self._io.read_bytes(self.len)
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                self.payload._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.DisplaySetting, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            self._io.write_u1(self.len)
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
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
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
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
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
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
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance) or (self.setting == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/display_setting/seq/0")
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            else:
                pass
                if len(self.payload) != self.len:
                    raise kaitaistruct.ConsistencyError(u"payload", self.len, len(self.payload))
            self._dirty = False


    class DisplaySettingQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.DisplaySettingQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(video_settings.VideoSettings.DisplaySettingId, self._io.read_u1())
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance) or (self.setting == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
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
            super(H6199.DisplaySettingQuery, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance) or (self.setting == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness) or (self.setting == video_settings.VideoSettings.DisplaySettingId.blank_screen)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/display_setting_query/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/display_setting_query/seq/1")

            self._dirty = False


    class DisplaySettingReply(ReadWriteKaitaiStruct):
        """A display setting as the lamp reports it."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.DisplaySettingReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(video_settings.VideoSettings.DisplaySettingId, self._io.read_u1())
            self.len = self._io.read_u1()
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.BlackBorderReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.BlankScreenReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.colour_calibration:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.ColourCalibrationReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_blank_screen:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.HdmiBlankScreenReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_input:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.HdmiInputReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.HdrContrastReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_saturation:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.SaturationReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_sensitivity:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.SaturationReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.WhiteBalanceReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.CalibrationReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_position:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.WhiteBalancePositionReply(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                self._raw_payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = H6199.WholeRelativeBrightnessReply(_io__raw_payload, self, self._root)
                self.payload._read()
            else:
                pass
                self.payload = self._io.read_bytes((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))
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
            elif _on == video_settings.VideoSettings.DisplaySettingId.colour_calibration:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_blank_screen:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_input:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_saturation:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_sensitivity:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_position:
                pass
                self.payload._fetch_instances()
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                self.payload._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.DisplaySettingReply, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            self._io.write_u1(self.len)
            _on = self.setting
            if _on == video_settings.VideoSettings.DisplaySettingId.black_border:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.blank_screen:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.colour_calibration:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_blank_screen:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_input:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdr_contrast:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_saturation:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_sensitivity:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_position:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)))))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + ((2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len))))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            else:
                pass
                self._io.write_bytes(self.payload)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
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
            elif _on == video_settings.VideoSettings.DisplaySettingId.colour_calibration:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_blank_screen:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.hdmi_input:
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
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_saturation:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.video_sensitivity:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance:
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
            elif _on == video_settings.VideoSettings.DisplaySettingId.white_balance_position:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == video_settings.VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            else:
                pass
                if len(self.payload) != (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)):
                    raise kaitaistruct.ConsistencyError(u"payload", (2 if self.setting == video_settings.VideoSettings.DisplaySettingId.hdr_contrast else (1 if  ((self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_calibrated) or (self.setting == video_settings.VideoSettings.DisplaySettingId.black_border) or (self.setting == video_settings.VideoSettings.DisplaySettingId.white_balance_position))  else self.len)), len(self.payload))
            self._dirty = False


    class Distribution(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.Distribution, self).__init__(_io)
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
            super(H6199.Distribution, self)._write__seq(io)
            self._io.write_bits_int_be(1, int(self.backwards))
            self._io.write_bits_int_be(3, self.unknown_extensions)
            self._io.write_bits_int_be(4, self.method)


        def _check(self):
            self._dirty = False


    class DiyPalette(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.DiyPalette, self).__init__(_io)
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
            super(H6199.DiyPalette, self)._write__seq(io)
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
            super(H6199.DiyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.signed_code = self._io.read_s2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.DiyReply, self)._write__seq(io)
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
            super(H6199.DiySelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.DiySelector, self)._write__seq(io)
            self._io.write_u2le(self.code)


        def _check(self):
            self._dirty = False


    class DreamviewReportReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.DreamviewReportReply, self).__init__(_io)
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
            super(H6199.DreamviewReportReply, self)._write__seq(io)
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


    class EarlyCommandsMusicReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.EarlyCommandsMusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(early_commands.EarlyCommands.MusicMode, self._io.read_u1())
            self.raw_sensitivity = self._io.read_u1()
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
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
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
                pass

            if self.has_colour_flag:
                pass

            if  ((self.has_colour_flag) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(H6199.EarlyCommandsMusicReply, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.raw_sensitivity)
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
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
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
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

            self._m_has_colour_flag = self.mode_id != early_commands.EarlyCommands.MusicMode.energetic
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

    class EarlyCommandsMusicSelector(ReadWriteKaitaiStruct):
        """Only rhythm code 0x05 carries a calm flag. Energetic carries no fixed colour."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.EarlyCommandsMusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(early_commands.EarlyCommands.MusicMode, self._io.read_u1())
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/early_commands_music_selector/seq/1")
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
                pass
                self.is_calm = self._io.read_u1()
                if not self.is_calm <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.is_calm, self._io, u"/types/early_commands_music_selector/seq/2")

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass
                self.has_fixed_colour = self._io.read_u1()
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, self._io, u"/types/early_commands_music_selector/seq/3")

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes(self.tail_size)
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
                pass

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass
                self.rgb._fetch_instances()



        def _write__seq(self, io=None):
            super(H6199.EarlyCommandsMusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode_id))
            self._io.write_u1(self.sensitivity)
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
                pass
                self._io.write_u1(self.is_calm)

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass
                self._io.write_u1(self.has_fixed_colour)

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass
                self.rgb._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)


        def _check(self):
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/early_commands_music_selector/seq/1")
            if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm:
                pass
                if not self.is_calm <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.is_calm, None, u"/types/early_commands_music_selector/seq/2")

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, None, u"/types/early_commands_music_selector/seq/3")

            if self.mode_id != early_commands.EarlyCommands.MusicMode.energetic:
                pass

            if len(self.unknown_tail) != self.tail_size:
                raise kaitaistruct.ConsistencyError(u"unknown_tail", self.tail_size, len(self.unknown_tail))
            self._dirty = False

        @property
        def tail_size(self):
            if hasattr(self, '_m_tail_size'):
                return self._m_tail_size

            self._m_tail_size = (14 if self.mode_id == early_commands.EarlyCommands.MusicMode.energetic else (9 if self.mode_id == early_commands.EarlyCommands.MusicMode.rhythm else 10))
            return getattr(self, '_m_tail_size', None)

        def _invalidate_tail_size(self):
            del self._m_tail_size

    class EarlyCommandsStaticColour(ReadWriteKaitaiStruct):
        """A Kelvin write carries its companion RGB in the colour field and the temperature beside it."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.EarlyCommandsStaticColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb = shared_values.SharedValues.Rgb(self._io)
            self.rgb._read()
            self.kelvin = self._io.read_u2be()
            self.mask = self._io.read_u2le()
            if not self.mask <= 32767:
                raise kaitaistruct.ValidationGreaterThanError(32767, self.mask, self._io, u"/types/early_commands_static_colour/seq/2")
            self.unknown_tail = self._io.read_bytes(self.tail_size)
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.EarlyCommandsStaticColour, self)._write__seq(io)
            self.rgb._write__seq(self._io)
            self._io.write_u2be(self.kelvin)
            self._io.write_u2le(self.mask)
            self._io.write_bytes(self.unknown_tail)


        def _check(self):
            if not self.mask <= 32767:
                raise kaitaistruct.ValidationGreaterThanError(32767, self.mask, None, u"/types/early_commands_static_colour/seq/2")
            if len(self.unknown_tail) != self.tail_size:
                raise kaitaistruct.ConsistencyError(u"unknown_tail", self.tail_size, len(self.unknown_tail))
            self._dirty = False

        @property
        def tail_size(self):
            if hasattr(self, '_m_tail_size'):
                return self._m_tail_size

            self._m_tail_size = 9
            return getattr(self, '_m_tail_size', None)

        def _invalidate_tail_size(self):
            del self._m_tail_size

    class EarlyPalette(ReadWriteKaitaiStruct):
        def __init__(self, allowed, _io=None, _parent=None, _root=None):
            super(H6199.EarlyPalette, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.allowed = allowed

        def _read(self):
            self.destination = self._io.read_u1()
            _ = self.destination
            if not  ((_ == int(effect_bodies.EffectBodies.DiyDestination.fixed)) or (self.allowed == effect_bodies.EffectBodies.DestinationPolicy.unrestricted) or ( ((self.allowed == effect_bodies.EffectBodies.DestinationPolicy.numbered) and (_ >= 1) and (_ <= 240)) )) :
                raise kaitaistruct.ValidationExprError(self.destination, self._io, u"/types/early_palette/seq/0")
            self.body = H6199.PaletteDiy(self._io, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.EarlyPalette, self)._write__seq(io)
            self._io.write_u1(self.destination)
            self.body._write__seq(self._io)


        def _check(self):
            _ = self.destination
            if not  ((_ == int(effect_bodies.EffectBodies.DiyDestination.fixed)) or (self.allowed == effect_bodies.EffectBodies.DestinationPolicy.unrestricted) or ( ((self.allowed == effect_bodies.EffectBodies.DestinationPolicy.numbered) and (_ >= 1) and (_ <= 240)) )) :
                raise kaitaistruct.ValidationExprError(self.destination, None, u"/types/early_palette/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class EarlyUploadBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.EarlyUploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.palette = H6199.EarlyPalette(effect_bodies.EffectBodies.DestinationPolicy.fixed, self._io, self, self._root)
            self.palette._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.EarlyUploadBody, self)._write__seq(io)
            self.palette._write__seq(self._io)


        def _check(self):
            if self.palette._root != self._root:
                raise kaitaistruct.ConsistencyError(u"palette", self._root, self.palette._root)
            if self.palette._parent != self:
                raise kaitaistruct.ConsistencyError(u"palette", self, self.palette._parent)
            if self.palette.allowed != effect_bodies.EffectBodies.DestinationPolicy.fixed:
                raise kaitaistruct.ConsistencyError(u"palette", effect_bodies.EffectBodies.DestinationPolicy.fixed, self.palette.allowed)
            self._dirty = False


    class EffectLayer(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.EffectLayer, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.applied_area = H6199.AppliedArea(self._io, self, self._root)
            self.applied_area._read()
            self.selection = H6199.LayerSelection(self._io, self, self._root)
            self.selection._read()
            self.layer_flags = H6199.LayerFlags(self._io, self, self._root)
            self.layer_flags._read()
            self.num_brightness_blocks = self._io.read_u1()
            self.brightness_blocks = []
            for i in range(self.num_brightness_blocks):
                _t_brightness_blocks = H6199.BrightnessBlock(self._io, self, self._root)
                try:
                    _t_brightness_blocks._read()
                finally:
                    self.brightness_blocks.append(_t_brightness_blocks)

            self.distribution = H6199.Distribution(self._io, self, self._root)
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

            self.selected_area_movement = H6199.Movement(self._io, self, self._root)
            self.selected_area_movement._read()
            self.overall_movement = H6199.Movement(self._io, self, self._root)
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
            super(H6199.EffectLayer, self)._write__seq(io)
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

    class FamilyVariant(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.FamilyVariant, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = self._io.read_u1()
            self.variant = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.FamilyVariant, self)._write__seq(io)
            self._io.write_u1(self.family)
            self._io.write_u1(self.variant)


        def _check(self):
            self._dirty = False


    class Flag(ReadWriteKaitaiStruct):
        """DreamView off (0) or on (1); also saturation as a percentage."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.Flag, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.Flag, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class FlagReply(ReadWriteKaitaiStruct):
        """DreamView off (0) or on (1); also saturation as a percentage."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.FlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.FlagReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class GroupSceneReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.GroupSceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.composite_id = self._io.read_s2le()
            self.codes = []
            for i in range(5):
                self.codes.append(self._io.read_s2le())

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.codes)):
                pass



        def _write__seq(self, io=None):
            super(H6199.GroupSceneReply, self)._write__seq(io)
            self._io.write_s2le(self.composite_id)
            for i in range(len(self.codes)):
                pass
                self._io.write_s2le(self.codes[i])

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.codes) != 5:
                raise kaitaistruct.ConsistencyError(u"codes", 5, len(self.codes))
            for i in range(len(self.codes)):
                pass

            self._dirty = False


    class HardwareQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.HardwareQueryBody, self).__init__(_io)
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
            super(H6199.HardwareQueryBody, self)._write__seq(io)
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
            super(H6199.HardwareVersionReply, self).__init__(_io)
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
            super(H6199.HardwareVersionReply, self)._write__seq(io)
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


    class HdmiBlankScreenReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.HdmiBlankScreenReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.seconds = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.HdmiBlankScreenReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u2le(self.seconds)


        def _check(self):
            self._dirty = False


    class HdmiInputReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.HdmiInputReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.port = self._io.read_u1()
            self.reserved = self._io.read_bits_int_be(4)
            self.connected = self._io.read_bits_int_be(4)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.HdmiInputReply, self)._write__seq(io)
            self._io.write_u1(self.port)
            self._io.write_bits_int_be(4, self.reserved)
            self._io.write_bits_int_be(4, self.connected)


        def _check(self):
            self._dirty = False


    class HdrContrastReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.HdrContrastReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.enabled = self._io.read_u1()
            self.position = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.HdrContrastReply, self)._write__seq(io)
            self._io.write_u1(self.enabled)
            self._io.write_u1(self.position)


        def _check(self):
            self._dirty = False


    class LampReportsBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.LampReportsBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.LampReportsBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class LayerFlags(ReadWriteKaitaiStruct):
        """Brightness algorithm 0..2 and brightness type 0..3; other values are preserved."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.LayerFlags, self).__init__(_io)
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
            super(H6199.LayerFlags, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.brightness_algorithm)
            self._io.write_bits_int_be(2, self.unknown_type_high)
            self._io.write_bits_int_be(1, int(self.brightness_gradient))
            self._io.write_bits_int_be(1, int(self.unknown_type_low))


        def _check(self):
            self._dirty = False


    class LayerRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.LayerRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H6199.EffectLayer(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.LayerRecord, self)._write__seq(io)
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
            super(H6199.LayerSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.select_type = KaitaiStream.resolve_enum(shared_values.SharedValues.SelectType, self._io.read_u1())
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                self.parameters = H6199.CustomSelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                self.parameters = H6199.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                self.parameters = H6199.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                self.parameters = H6199.RandomSelection(self._io, self, self._root)
                self.parameters._read()
            else:
                pass
                self.parameters = H6199.UnknownSelection(self._io, self, self._root)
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
            super(H6199.LayerSelection, self)._write__seq(io)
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
            super(H6199.LayeredEffect, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = H6199.LayerRecord(self._io, self, self._root)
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
            super(H6199.LayeredEffect, self)._write__seq(io)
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
            super(H6199.LevelsReply, self).__init__(_io)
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
            super(H6199.LevelsReply, self)._write__seq(io)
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
            super(H6199.LightStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.is_on = self._io.read_bits_int_be(1) != 0
            self.parts = []
            i = 0
            while not self._io.is_eof():
                _t_parts = H6199.PartStatusReply(self._io, self, self._root)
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
            super(H6199.LightStatusReply, self)._write__seq(io)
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
            super(H6199.MemberConnection, self).__init__(_io)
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
            super(H6199.MemberConnection, self)._write__seq(io)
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
            super(H6199.MemberLevel, self).__init__(_io)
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
            super(H6199.MemberLevel, self)._write__seq(io)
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
            super(H6199.MembersReply, self).__init__(_io)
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
            super(H6199.MembersReply, self)._write__seq(io)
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


    class ModuleQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ModuleQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview.Dreamview.ModuleSetting, self._io.read_u1())
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/module_query/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H6199.ModuleQuery, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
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
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/module_query/seq/1")

            self._dirty = False


    class ModuleReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ModuleReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview.Dreamview.ModuleSetting, self._io.read_u1())
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.ModuleReply, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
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
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class ModuleState(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.ModuleState, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview.Dreamview.ModuleSetting, self._io.read_u1())
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.Flag(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.ModuleState, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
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
            _on = self.setting
            if _on == dreamview.Dreamview.ModuleSetting.same_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class Movement(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.Movement, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.flags = H6199.MovementFlags(self._io, self, self._root)
            self.flags._read()
            self.interval = self._io.read_u1()
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.flags._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.Movement, self)._write__seq(io)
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
            super(H6199.MovementFlags, self).__init__(_io)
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
            super(H6199.MovementFlags, self)._write__seq(io)
            self._io.write_bits_int_be(3, self.unknown_high)
            self._io.write_bits_int_be(1, int(self.enabled))
            self._io.write_bits_int_be(1, int(self.unknown_middle))
            self._io.write_bits_int_be(1, int(self.enter_exit_effect))
            self._io.write_bits_int_be(2, self.direction)


        def _check(self):
            self._dirty = False


    class Multi(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(standard_commands.StandardCommands.MultiSub, self._io.read_u1())
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.video) or (self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.static) or (self.sub == standard_commands.StandardCommands.MultiSub.early_static_colour) or (self.sub == standard_commands.StandardCommands.MultiSub.early_music)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6199.DiySelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.early_music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6199.EarlyCommandsMusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.early_static_colour:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6199.EarlyCommandsStaticColour(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6199.MusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6199.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6199.StaticCmd(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.video:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6199.VideoCommand(_io__raw_sub_body, self, self._root)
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
            elif _on == standard_commands.StandardCommands.MultiSub.early_music:
                pass
                self.sub_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.MultiSub.early_static_colour:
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
            super(H6199.Multi, self)._write__seq(io)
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
            elif _on == standard_commands.StandardCommands.MultiSub.early_music:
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
            elif _on == standard_commands.StandardCommands.MultiSub.early_static_colour:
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
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.video) or (self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.static) or (self.sub == standard_commands.StandardCommands.MultiSub.early_static_colour) or (self.sub == standard_commands.StandardCommands.MultiSub.early_music)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, None, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == standard_commands.StandardCommands.MultiSub.early_music:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == standard_commands.StandardCommands.MultiSub.early_static_colour:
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


    class MusicReply(ReadWriteKaitaiStruct):
        """Both selectors use the layout of the connected controller."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.MusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._should_write_modern_music = False
            self.modern_music__enabled = True
            self._should_write_original_music = False
            self.original_music__enabled = True

        def _read(self):
            self.payload = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _ = self.modern_music
            if hasattr(self, '_m_modern_music'):
                pass
                self._m_modern_music._fetch_instances()

            _ = self.original_music
            if hasattr(self, '_m_original_music'):
                pass
                self._m_original_music._fetch_instances()



        def _write__seq(self, io=None):
            super(H6199.MusicReply, self)._write__seq(io)
            self._should_write_modern_music = self.modern_music__enabled
            self._should_write_original_music = self.original_music__enabled
            self._io.write_bytes(self.payload)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"payload", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.modern_music__enabled:
                pass
                if self._m_modern_music.short_uploads != False:
                    raise kaitaistruct.ConsistencyError(u"modern_music", False, self._m_modern_music.short_uploads)

            if self.original_music__enabled:
                pass
                if self._m_original_music._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"original_music", self._root, self._m_original_music._root)
                if self._m_original_music._parent != self:
                    raise kaitaistruct.ConsistencyError(u"original_music", self, self._m_original_music._parent)

            self._dirty = False

        @property
        def modern_music(self):
            if self._should_write_modern_music:
                self._write_modern_music()
            if hasattr(self, '_m_modern_music'):
                return self._m_modern_music

            if not self.modern_music__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(0)
            self._m_modern_music = standard_status.StandardStatus.StyledMusicReply(False, self._io)
            self._m_modern_music._read()
            self._io.seek(_pos)
            return getattr(self, '_m_modern_music', None)

        @modern_music.setter
        def modern_music(self, v):
            self._dirty = True
            self._m_modern_music = v

        def _write_modern_music(self):
            self._should_write_modern_music = False
            _pos = self._io.pos()
            self._io.seek(0)
            self._m_modern_music._write__seq(self._io)
            self._io.seek(_pos)

        @property
        def original_music(self):
            if self._should_write_original_music:
                self._write_original_music()
            if hasattr(self, '_m_original_music'):
                return self._m_original_music

            if not self.original_music__enabled:
                return None

            _pos = self._io.pos()
            self._io.seek(0)
            self._m_original_music = H6199.EarlyCommandsMusicReply(self._io, self, self._root)
            self._m_original_music._read()
            self._io.seek(_pos)
            return getattr(self, '_m_original_music', None)

        @original_music.setter
        def original_music(self, v):
            self._dirty = True
            self._m_original_music = v

        def _write_original_music(self):
            self._should_write_original_music = False
            _pos = self._io.pos()
            self._io.seek(0)
            self._m_original_music._write__seq(self._io)
            self._io.seek(_pos)


    class MusicSelector(ReadWriteKaitaiStruct):
        """Modes with an uploaded body report only the mode and sensitivity. The others add a style, and a colour when the fixed-colour flag is not zero.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.MusicSelector, self).__init__(_io)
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
            super(H6199.MusicSelector, self)._write__seq(io)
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

    class Notify(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H6199.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.early_upload) or (self.header == framing.Framing.Prefix.report)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.StatusReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.WithDreamviewReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.AckReply(int(self.header), _io__raw_body, self, self._root)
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
            super(H6199.Notify, self)._write__seq(io)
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
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.early_upload) or (self.header == framing.Framing.Prefix.report)) :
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


    class PaletteDiy(ReadWriteKaitaiStruct):
        """Single-family (family != 0xff) and combined-family DIY bodies (upload subtype 4)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.PaletteDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.DiyFamily, self._io.read_u1())
            _on = self.family
            if _on == effect_bodies.EffectBodies.DiyFamily.combined:
                pass
                self.body = H6199.CombinedDiy(self._io, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.DiyFamily.strike:
                pass
                self.body = H6199.StrikeDiy(self._io, self, self._root)
                self.body._read()
            else:
                pass
                self.body = H6199.SingleDiy(self._io, self, self._root)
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
            super(H6199.PaletteDiy, self)._write__seq(io)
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


    class PaletteScene(ReadWriteKaitaiStruct):
        """Type-1 catalogue scene body (upload subtype 1)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.PaletteScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.brightness_flag = self._io.read_bits_int_be(1) != 0
            self.layout = self._io.read_bits_int_be(3)
            self.unknown_flag = self._io.read_bits_int_be(1) != 0
            self.colour_stride = self._io.read_bits_int_be(3)
            _ = self.colour_stride
            if not  ((self.layout <= 1) and ( ((self.colour_stride == 3) or ( ((self.layout == 1) and (self.colour_stride == 5)) )) )) :
                raise kaitaistruct.ValidationExprError(self.colour_stride, self._io, u"/types/palette_scene/seq/3")
            self.num_steps = self._io.read_u1()
            self.steps = []
            for i in range(self.num_steps):
                _on = self.layout
                if _on == 0:
                    pass
                    _t_steps = H6199.PaletteStep(self._io, self, self._root)
                    try:
                        _t_steps._read()
                    finally:
                        self.steps.append(_t_steps)
                elif _on == 1:
                    pass
                    _t_steps = H6199.PaletteStepInlineColour(self._io, self, self._root)
                    try:
                        _t_steps._read()
                    finally:
                        self.steps.append(_t_steps)

            if self.layout == 0:
                pass
                self.num_palette = self._io.read_u1()

            if self.layout == 0:
                pass
                self.palette = []
                for i in range(self.num_palette):
                    _t_palette = shared_values.SharedValues.Rgb(self._io)
                    try:
                        _t_palette._read()
                    finally:
                        self.palette.append(_t_palette)


            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/palette_scene/seq/8")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.steps)):
                pass
                _on = self.layout
                if _on == 0:
                    pass
                    self.steps[i]._fetch_instances()
                elif _on == 1:
                    pass
                    self.steps[i]._fetch_instances()

            if self.layout == 0:
                pass

            if self.layout == 0:
                pass
                for i in range(len(self.palette)):
                    pass
                    self.palette[i]._fetch_instances()


            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6199.PaletteScene, self)._write__seq(io)
            self._io.write_bits_int_be(1, int(self.brightness_flag))
            self._io.write_bits_int_be(3, self.layout)
            self._io.write_bits_int_be(1, int(self.unknown_flag))
            self._io.write_bits_int_be(3, self.colour_stride)
            self._io.write_u1(self.num_steps)
            for i in range(len(self.steps)):
                pass
                _on = self.layout
                if _on == 0:
                    pass
                    self.steps[i]._write__seq(self._io)
                elif _on == 1:
                    pass
                    self.steps[i]._write__seq(self._io)

            if self.layout == 0:
                pass
                self._io.write_u1(self.num_palette)

            if self.layout == 0:
                pass
                for i in range(len(self.palette)):
                    pass
                    self.palette[i]._write__seq(self._io)


            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            _ = self.colour_stride
            if not  ((self.layout <= 1) and ( ((self.colour_stride == 3) or ( ((self.layout == 1) and (self.colour_stride == 5)) )) )) :
                raise kaitaistruct.ValidationExprError(self.colour_stride, None, u"/types/palette_scene/seq/3")
            if len(self.steps) != self.num_steps:
                raise kaitaistruct.ConsistencyError(u"steps", self.num_steps, len(self.steps))
            for i in range(len(self.steps)):
                pass
                _on = self.layout
                if _on == 0:
                    pass
                    if self.steps[i]._root != self._root:
                        raise kaitaistruct.ConsistencyError(u"steps", self._root, self.steps[i]._root)
                    if self.steps[i]._parent != self:
                        raise kaitaistruct.ConsistencyError(u"steps", self, self.steps[i]._parent)
                elif _on == 1:
                    pass
                    if self.steps[i]._root != self._root:
                        raise kaitaistruct.ConsistencyError(u"steps", self._root, self.steps[i]._root)
                    if self.steps[i]._parent != self:
                        raise kaitaistruct.ConsistencyError(u"steps", self, self.steps[i]._parent)

            if self.layout == 0:
                pass

            if self.layout == 0:
                pass
                if len(self.palette) != self.num_palette:
                    raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
                for i in range(len(self.palette)):
                    pass


            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/palette_scene/seq/8")

            self._dirty = False


    class PaletteStep(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.PaletteStep, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()
            self.value = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.colour._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.PaletteStep, self)._write__seq(io)
            self.colour._write__seq(self._io)
            self._io.write_u2le(self.value)


        def _check(self):
            self._dirty = False


    class PaletteStepInlineColour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.PaletteStepInlineColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.param = H6199.PaletteStep(self._io, self, self._root)
            self.param._read()
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()
            if self._parent.colour_stride == 5:
                pass
                self.unknown_extra = self._io.read_u2le()

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.param._fetch_instances()
            self.colour._fetch_instances()
            if self._parent.colour_stride == 5:
                pass



        def _write__seq(self, io=None):
            super(H6199.PaletteStepInlineColour, self)._write__seq(io)
            self.param._write__seq(self._io)
            self.colour._write__seq(self._io)
            if self._parent.colour_stride == 5:
                pass
                self._io.write_u2le(self.unknown_extra)



        def _check(self):
            if self.param._root != self._root:
                raise kaitaistruct.ConsistencyError(u"param", self._root, self.param._root)
            if self.param._parent != self:
                raise kaitaistruct.ConsistencyError(u"param", self, self.param._parent)
            if self._parent.colour_stride == 5:
                pass

            self._dirty = False


    class PartStatusReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.PartStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.enabled = self._io.read_bits_int_be(1) != 0
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.PartStatusReply, self)._write__seq(io)
            self._io.write_bits_int_be(7, self.unknown_flags)
            self._io.write_bits_int_be(1, int(self.enabled))


        def _check(self):
            self._dirty = False


    class PowerCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.PowerCmd, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class PowerReply(ReadWriteKaitaiStruct):
        """Only the first byte is power."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.PowerReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class QuantitySelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.QuantitySelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.quantity = self._io.read_u2be()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.QuantitySelection, self)._write__seq(io)
            self._io.write_u2be(self.quantity)


        def _check(self):
            self._dirty = False


    class RandomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.RandomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.maximum = self._io.read_u1()
            self.minimum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.RandomSelection, self)._write__seq(io)
            self._io.write_u1(self.maximum)
            self._io.write_u1(self.minimum)


        def _check(self):
            self._dirty = False


    class RelativeBrightness(ReadWriteKaitaiStruct):
        """Brightness of each screen edge, as a percentage of the strip's."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.RelativeBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(1)
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, self._io, u"/types/relative_brightness/seq/0")
            self.num_edges = self._io.read_u1()
            self.edges = []
            for i in range(self.num_edges):
                self.edges.append(self._io.read_u1())

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.edges)):
                pass



        def _write__seq(self, io=None):
            super(H6199.RelativeBrightness, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            self._io.write_u1(self.num_edges)
            for i in range(len(self.edges)):
                pass
                self._io.write_u1(self.edges[i])

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.selector) != 1:
                raise kaitaistruct.ConsistencyError(u"selector", 1, len(self.selector))
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, None, u"/types/relative_brightness/seq/0")
            if len(self.edges) != self.num_edges:
                raise kaitaistruct.ConsistencyError(u"edges", self.num_edges, len(self.edges))
            for i in range(len(self.edges)):
                pass

            self._dirty = False


    class RelativeBrightnessQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.RelativeBrightnessQuery, self).__init__(_io)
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
            super(H6199.RelativeBrightnessQuery, self)._write__seq(io)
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


    class Sample(ReadWriteKaitaiStruct):
        """Which part of the picture the members follow, and for what content."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.Sample, self).__init__(_io)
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
            super(H6199.Sample, self)._write__seq(io)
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
            super(H6199.SampleReply, self).__init__(_io)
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
            super(H6199.SampleReply, self)._write__seq(io)
            self._io.write_u1(int(self.area))
            self._io.write_u1(int(self.content))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SaturationReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.SaturationReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.SaturationReply, self)._write__seq(io)
            self._io.write_u1(self.level)


        def _check(self):
            self._dirty = False


    class SceneReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.SceneReply, self)._write__seq(io)
            self._io.write_u2le(self.scene_id)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SceneWithMusic(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.SceneWithMusic, self).__init__(_io)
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
            super(H6199.SceneWithMusic, self)._write__seq(io)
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
            super(H6199.SegmentMask, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.bits = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.SegmentMask, self)._write__seq(io)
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
            super(H6199.SegmentPageReply, self).__init__(_io)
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
                _t_segments = H6199.SegmentRecordReply(self._io, self, self._root)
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
            super(H6199.SegmentPageReply, self)._write__seq(io)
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
            super(H6199.SegmentQueryBody, self).__init__(_io)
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
            super(H6199.SegmentQueryBody, self)._write__seq(io)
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
            super(H6199.SegmentRecordReply, self).__init__(_io)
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
            super(H6199.SegmentRecordReply, self)._write__seq(io)
            self._io.write_u1(self.brightness)
            self.colour._write__seq(self._io)


        def _check(self):
            self._dirty = False


    class SingleDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.SingleDiy, self).__init__(_io)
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
            self.palette = H6199.DiyPalette(_io__raw_palette, self, self._root)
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
            super(H6199.SingleDiy, self)._write__seq(io)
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
            super(H6199.Sound, self).__init__(_io)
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
            super(H6199.Sound, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(self.softness)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SoundReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.SoundReply, self).__init__(_io)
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
            super(H6199.SoundReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(self.softness)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StaticBrightness(ReadWriteKaitaiStruct):
        """Segment-relative brightness, not the level of a white colour-temperature mode. It compounds with master brightness.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.StaticBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self._raw_mask = self._io.read_bytes_full()
            _io__raw_mask = KaitaiStream(BytesIO(self._raw_mask))
            self.mask = H6199.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.StaticBrightness, self)._write__seq(io)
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
            super(H6199.StaticCmd, self).__init__(_io)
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
                self.static_body = H6199.StaticBrightness(_io__raw_static_body, self, self._root)
                self.static_body._read()
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                self._raw_static_body = self._io.read_bytes(15)
                _io__raw_static_body = KaitaiStream(BytesIO(self._raw_static_body))
                self.static_body = H6199.StaticColour(_io__raw_static_body, self, self._root)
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
            super(H6199.StaticCmd, self)._write__seq(io)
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
            super(H6199.StaticColour, self).__init__(_io)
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
            self.mask = H6199.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.StaticColour, self)._write__seq(io)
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
            super(H6199.StaticReply, self).__init__(_io)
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
            super(H6199.StaticReply, self)._write__seq(io)
            self._io.write_u1(self.sub)
            self._io.write_s2be(self.kelvin)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StatusQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.colour_segments) or (self.domain == standard_queries.StandardQueries.Domain.strip_direction) or (self.domain == standard_queries.StandardQueries.Domain.camera_position) or (self.domain == standard_queries.StandardQueries.Domain.camera_status) or (self.domain == standard_queries.StandardQueries.Domain.gradual) or (self.domain == standard_queries.StandardQueries.Domain.wifi_hardware) or (self.domain == standard_queries.StandardQueries.Domain.wifi_firmware) or (self.domain == standard_queries.StandardQueries.Domain.display_setting) or (self.domain == standard_queries.StandardQueries.Domain.relative_brightness) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_members) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_brightness) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_saturation) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_sample) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_sound) or (self.domain == standard_queries.StandardQueries.Domain.dreamview) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.camera_position:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.camera_status:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ColourModeQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.colour_segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.SegmentQueryBody(4, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.display_setting:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.DisplaySettingQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_members:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ModuleQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sample:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_saturation:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sound:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.HardwareQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.relative_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.RelativeBrightnessQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.SegmentQueryBody(4, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.strip_direction:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.wifi_firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.wifi_hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.camera_position:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.camera_status:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.colour_segments:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.display_setting:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_members:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sample:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_saturation:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sound:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.firmware:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.gradual:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.relative_brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.strip_direction:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.wifi_firmware:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.wifi_hardware:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.StatusQuery, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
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
            elif _on == standard_queries.StandardQueries.Domain.camera_position:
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
            elif _on == standard_queries.StandardQueries.Domain.camera_status:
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
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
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
            elif _on == standard_queries.StandardQueries.Domain.colour_segments:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_brightness:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_members:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sample:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_saturation:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sound:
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
            elif _on == standard_queries.StandardQueries.Domain.firmware:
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
            elif _on == standard_queries.StandardQueries.Domain.gradual:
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
            elif _on == standard_queries.StandardQueries.Domain.power:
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
            elif _on == standard_queries.StandardQueries.Domain.strip_direction:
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
            elif _on == standard_queries.StandardQueries.Domain.wifi_firmware:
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
            elif _on == standard_queries.StandardQueries.Domain.wifi_hardware:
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
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.colour_segments) or (self.domain == standard_queries.StandardQueries.Domain.strip_direction) or (self.domain == standard_queries.StandardQueries.Domain.camera_position) or (self.domain == standard_queries.StandardQueries.Domain.camera_status) or (self.domain == standard_queries.StandardQueries.Domain.gradual) or (self.domain == standard_queries.StandardQueries.Domain.wifi_hardware) or (self.domain == standard_queries.StandardQueries.Domain.wifi_firmware) or (self.domain == standard_queries.StandardQueries.Domain.display_setting) or (self.domain == standard_queries.StandardQueries.Domain.relative_brightness) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_members) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_brightness) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_saturation) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_sample) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_sound) or (self.domain == standard_queries.StandardQueries.Domain.dreamview) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.camera_position:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.camera_status:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.colour_segments:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.group_count != 4:
                    raise kaitaistruct.ConsistencyError(u"body", 4, self.body.group_count)
            elif _on == standard_queries.StandardQueries.Domain.display_setting:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.dreamview:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.dreamview_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.dreamview_members:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sample:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.dreamview_saturation:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.dreamview_sound:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.firmware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.gradual:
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
            elif _on == standard_queries.StandardQueries.Domain.power:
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
            elif _on == standard_queries.StandardQueries.Domain.strip_direction:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.wifi_firmware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.wifi_hardware:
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


    class StatusReply(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H6199.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.colour_segments) or (self.domain == standard_status.StandardStatus.Domain.strip_direction) or (self.domain == standard_status.StandardStatus.Domain.camera_position) or (self.domain == standard_status.StandardStatus.Domain.camera_status) or (self.domain == standard_status.StandardStatus.Domain.gradual) or (self.domain == standard_status.StandardStatus.Domain.wifi_hardware) or (self.domain == standard_status.StandardStatus.Domain.wifi_firmware) or (self.domain == standard_status.StandardStatus.Domain.display_setting) or (self.domain == standard_status.StandardStatus.Domain.relative_brightness) or (self.domain == standard_status.StandardStatus.Domain.dreamview_members) or (self.domain == standard_status.StandardStatus.Domain.dreamview_brightness) or (self.domain == standard_status.StandardStatus.Domain.dreamview_saturation) or (self.domain == standard_status.StandardStatus.Domain.dreamview_sample) or (self.domain == standard_status.StandardStatus.Domain.dreamview_sound) or (self.domain == standard_status.StandardStatus.Domain.dreamview) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.camera_position:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ControlValueReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.camera_status:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.CameraReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ColourModeReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ColourSegmentPageReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.display_setting:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.DisplaySettingReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.LevelsReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_members:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ConnectionsReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ModuleReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_sample:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.SampleReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_saturation:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_sound:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.SoundReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ControlValueReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.HardwareVersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.relative_brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = standard_status.StandardStatus.RelativeBrightnessReply(_io__raw_body)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.SegmentPageReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.strip_direction:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.ControlValueReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.wifi_firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.wifi_hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.VersionReply(_io__raw_body, self, self._root)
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
            elif _on == standard_status.StandardStatus.Domain.camera_position:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.camera_status:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.colour_segments:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.display_setting:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_brightness:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_members:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_sample:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_saturation:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_sound:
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
            elif _on == standard_status.StandardStatus.Domain.power:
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
            super(H6199.StatusReply, self)._write__seq(io)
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
            elif _on == standard_status.StandardStatus.Domain.camera_position:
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
            elif _on == standard_status.StandardStatus.Domain.colour_segments:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_brightness:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_members:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_sample:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_saturation:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_sound:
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
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.colour_segments) or (self.domain == standard_status.StandardStatus.Domain.strip_direction) or (self.domain == standard_status.StandardStatus.Domain.camera_position) or (self.domain == standard_status.StandardStatus.Domain.camera_status) or (self.domain == standard_status.StandardStatus.Domain.gradual) or (self.domain == standard_status.StandardStatus.Domain.wifi_hardware) or (self.domain == standard_status.StandardStatus.Domain.wifi_firmware) or (self.domain == standard_status.StandardStatus.Domain.display_setting) or (self.domain == standard_status.StandardStatus.Domain.relative_brightness) or (self.domain == standard_status.StandardStatus.Domain.dreamview_members) or (self.domain == standard_status.StandardStatus.Domain.dreamview_brightness) or (self.domain == standard_status.StandardStatus.Domain.dreamview_saturation) or (self.domain == standard_status.StandardStatus.Domain.dreamview_sample) or (self.domain == standard_status.StandardStatus.Domain.dreamview_sound) or (self.domain == standard_status.StandardStatus.Domain.dreamview) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.camera_position:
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
            elif _on == standard_status.StandardStatus.Domain.colour_segments:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.segment_count != self.segment_count:
                    raise kaitaistruct.ConsistencyError(u"body", self.segment_count, self.body.segment_count)
                if self.body.group_size != self.segment_group_size:
                    raise kaitaistruct.ConsistencyError(u"body", self.segment_group_size, self.body.group_size)
            elif _on == standard_status.StandardStatus.Domain.display_setting:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.dreamview:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.dreamview_brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.dreamview_members:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_sample:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.dreamview_saturation:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.dreamview_sound:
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
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.relative_brightness:
                pass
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
            super(H6199.StrikeDiy, self).__init__(_io)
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
            self.palette = H6199.DiyPalette(_io__raw_palette, self, self._root)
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
            super(H6199.StrikeDiy, self)._write__seq(io)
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


    class UnknownSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.UnknownSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.parameters = self._io.read_bytes(2)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.UnknownSelection, self)._write__seq(io)
            self._io.write_bytes(self.parameters)


        def _check(self):
            if len(self.parameters) != 2:
                raise kaitaistruct.ConsistencyError(u"parameters", 2, len(self.parameters))
            self._dirty = False


    class UploadBody(ReadWriteKaitaiStruct):
        """A reassembled upload, including its zero padding to whole frames."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_scene) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.layered_effect) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_diy)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.LayeredEffect(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.PaletteDiy(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.PaletteScene(_io__raw_body, self, self._root)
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.UploadBody, self)._write__seq(io)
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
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
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_scene) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.layered_effect) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_diy)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, None, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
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
            super(H6199.VersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.text_bytes = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.VersionReply, self)._write__seq(io)
            self._io.write_bytes(self.text_bytes)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"text_bytes", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class VideoCommand(ReadWriteKaitaiStruct):
        """Every setting travels together, so an edit repeats the others as the lamp reported them. The fields repeated unchanged carry no limit here; what a user may ask for is limited by the model's video contract.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.VideoCommand, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.capture = self._io.read_u1()
            self.source = KaitaiStream.resolve_enum(selectors.Selectors.VideoSource, self._io.read_u1())
            if not  ((self.source == selectors.Selectors.VideoSource.movie) or (self.source == selectors.Selectors.VideoSource.game)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.source, self._io, u"/types/video_command/seq/1")
            self.saturation = self._io.read_u1()
            if not self.saturation >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.saturation, self._io, u"/types/video_command/seq/2")
            if not self.saturation <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.saturation, self._io, u"/types/video_command/seq/2")
            self.sound_effects = self._io.read_u1()
            if not self.sound_effects <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.sound_effects, self._io, u"/types/video_command/seq/3")
            self.softness = self._io.read_u1()
            self.brightness = self._io.read_u1()
            self.padding = self._io.read_bytes(10)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.VideoCommand, self)._write__seq(io)
            self._io.write_u1(self.capture)
            self._io.write_u1(int(self.source))
            self._io.write_u1(self.saturation)
            self._io.write_u1(self.sound_effects)
            self._io.write_u1(self.softness)
            self._io.write_u1(self.brightness)
            self._io.write_bytes(self.padding)


        def _check(self):
            if not  ((self.source == selectors.Selectors.VideoSource.movie) or (self.source == selectors.Selectors.VideoSource.game)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.source, None, u"/types/video_command/seq/1")
            if not self.saturation >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.saturation, None, u"/types/video_command/seq/2")
            if not self.saturation <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.saturation, None, u"/types/video_command/seq/2")
            if not self.sound_effects <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.sound_effects, None, u"/types/video_command/seq/3")
            if len(self.padding) != 10:
                raise kaitaistruct.ConsistencyError(u"padding", 10, len(self.padding))
            self._dirty = False


    class VideoReply(ReadWriteKaitaiStruct):
        """Signed slider readings. Sound is on only for 1."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.VideoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.capture = self._io.read_u1()
            self.source = KaitaiStream.resolve_enum(selectors.Selectors.VideoSource, self._io.read_u1())
            self.saturation = self._io.read_s1()
            self.sound_effects = self._io.read_u1()
            self.softness = self._io.read_s1()
            self.brightness = self._io.read_s1()
            self.unread = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.VideoReply, self)._write__seq(io)
            self._io.write_u1(self.capture)
            self._io.write_u1(int(self.source))
            self._io.write_s1(self.saturation)
            self._io.write_u1(self.sound_effects)
            self._io.write_s1(self.softness)
            self._io.write_s1(self.brightness)
            self._io.write_bytes(self.unread)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unread", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class VideoSettingsWhiteBalanceReply(ReadWriteKaitaiStruct):
        """A position on the lamp's white-balance scale, sent as its red and blue gains. Not manual (0) leaves the gains to the lamp.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.VideoSettingsWhiteBalanceReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.manual = self._io.read_u1()
            self.red = self._io.read_u1()
            self.blue = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.VideoSettingsWhiteBalanceReply, self)._write__seq(io)
            self._io.write_u1(self.manual)
            self._io.write_u1(self.red)
            self._io.write_u1(self.blue)


        def _check(self):
            self._dirty = False


    class WhiteBalance(ReadWriteKaitaiStruct):
        """A position on the lamp's white-balance scale, sent as its red and blue gains. Not manual (0) leaves the gains to the lamp.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.WhiteBalance, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.manual = self._io.read_u1()
            if not self.manual <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.manual, self._io, u"/types/white_balance/seq/0")
            self.red = self._io.read_u1()
            self.blue = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.WhiteBalance, self)._write__seq(io)
            self._io.write_u1(self.manual)
            self._io.write_u1(self.red)
            self._io.write_u1(self.blue)


        def _check(self):
            if not self.manual <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.manual, None, u"/types/white_balance/seq/0")
            self._dirty = False


    class WhiteBalancePositionReply(ReadWriteKaitaiStruct):
        """The raw position; a value outside the writable scale stays unknown."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.WhiteBalancePositionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.position = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.WhiteBalancePositionReply, self)._write__seq(io)
            self._io.write_u1(self.position)


        def _check(self):
            self._dirty = False


    class WhiteBalanceReply(ReadWriteKaitaiStruct):
        """The gains a reset restores, then the gains in use."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.WhiteBalanceReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.reset = H6199.VideoSettingsWhiteBalanceReply(self._io, self, self._root)
            self.reset._read()
            self.current = H6199.VideoSettingsWhiteBalanceReply(self._io, self, self._root)
            self.current._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.reset._fetch_instances()
            self.current._fetch_instances()


        def _write__seq(self, io=None):
            super(H6199.WhiteBalanceReply, self)._write__seq(io)
            self.reset._write__seq(self._io)
            self.current._write__seq(self._io)


        def _check(self):
            if self.reset._root != self._root:
                raise kaitaistruct.ConsistencyError(u"reset", self._root, self.reset._root)
            if self.reset._parent != self:
                raise kaitaistruct.ConsistencyError(u"reset", self, self.reset._parent)
            if self.current._root != self._root:
                raise kaitaistruct.ConsistencyError(u"current", self._root, self.current._root)
            if self.current._parent != self:
                raise kaitaistruct.ConsistencyError(u"current", self, self.current._parent)
            self._dirty = False


    class WholeRelativeBrightness(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.WholeRelativeBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = self._io.read_u1()
            if not self.level >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.level, self._io, u"/types/whole_relative_brightness/seq/0")
            if not self.level <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.level, self._io, u"/types/whole_relative_brightness/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.WholeRelativeBrightness, self)._write__seq(io)
            self._io.write_u1(self.level)


        def _check(self):
            if not self.level >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.level, None, u"/types/whole_relative_brightness/seq/0")
            if not self.level <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.level, None, u"/types/whole_relative_brightness/seq/0")
            self._dirty = False


    class WholeRelativeBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.WholeRelativeBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6199.WholeRelativeBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.level)


        def _check(self):
            self._dirty = False


    class WithDreamviewReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.WithDreamviewReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.report = KaitaiStream.resolve_enum(lamp_reports.LampReports.Report, self._io.read_u1())
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail) or (self.report == lamp_reports.LampReports.Report.members) or (self.report == lamp_reports.LampReports.Report.dreamview)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, self._io, u"/types/with_dreamview_reply/seq/0")
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.DetailReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.DreamviewReportReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.MembersReply(_io__raw_body, self, self._root)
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
            super(H6199.WithDreamviewReply, self)._write__seq(io)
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
                raise kaitaistruct.ValidationNotAnyOfError(self.report, None, u"/types/with_dreamview_reply/seq/0")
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


    class Write(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6199.Write, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.early_upload)) :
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
                self.body = H6199.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.early_upload:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = early_upload.EarlyUpload.FrameBody(_io__raw_body)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6199.StatusQuery(_io__raw_body, self, self._root)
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
            elif _on == framing.Framing.Prefix.early_upload:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.query:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6199.Write, self)._write__seq(io)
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
            elif _on == framing.Framing.Prefix.early_upload:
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
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.early_upload)) :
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
            elif _on == framing.Framing.Prefix.early_upload:
                pass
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
            super(H6199.ZeroBody, self).__init__(_io)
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
            super(H6199.ZeroBody, self)._write__seq(io)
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




H6199.VideoCommand.padding = bytes(10)
H6199.RelativeBrightness.selector = b'\x01'
H6199.HardwareQueryBody.selector = b'\x03'
H6199.RelativeBrightnessQuery.selector = b'\x01'
H6199.HardwareVersionReply.prefix = b'\x03'
