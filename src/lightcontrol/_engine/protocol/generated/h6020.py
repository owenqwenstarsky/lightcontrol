# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import bulk_status
from . import dreamview_module
from . import effect_bodies
from . import framing
from . import lamp_reports
from . import shared_values
from . import standard_commands
from . import standard_queries
from . import standard_status
from . import upload
from . import upload16
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H6020(ReadWriteKaitaiStruct):
    """A colour-changing table lamp with a built-in JBL speaker."""

    class DrawingTarget(IntEnum):
        all = 1
        lamp = 2
        base = 3

    class Effect(IntEnum):
        breathe = 1
        gradient = 2
        fire = 3
        rainbow = 4
        dream = 5
        hopping = 7
        fireworks = 8
        smudge = 9
        ripple = 10
        flexing = 11
        flexing_shape = 12
        kaleidoscope = 13
        stacking = 14
        stacking_shape = 15
        alternate = 16
        alternate_shape = 17
        bouncing_ball = 18
        snake = 19
        candy_crush = 20
        stripes = 21

    class Movement(IntEnum):
        up = 1
        down = 2
        diffuse = 4
        gather = 5
        vertical = 6
        horizontal = 7
        clockwise = 8
        anticlockwise = 9

    class MusicMode(IntEnum):
        rhythm = 56
        energetic = 57
        fire = 64
        separation = 65
        hopping = 66
        bloom = 67
        gridding = 68
        ripple = 69
        kaleidoscope = 70
        meteor_shower = 71
        flexing = 72
        sky = 73
        color_painting = 74
        dandelion = 75
        drifting = 76
        windmill = 77
        beat_a = 78
        beat_b = 79

    class MusicRotation(IntEnum):
        clockwise = 0
        counterclockwise = 1

    class MusicSpread(IntEnum):
        up = 1
        spread = 3
        down = 5

    class MusicVertical(IntEnum):
        up = 0
        down = 1

    class Outline(IntEnum):
        circle = 1
        square = 2
        diamond = 3

    class PresetOperation(IntEnum):
        add = 3
        reorder = 4

    class RasterCapacity(IntEnum):
        outer = 5
        middle = 10
    def __init__(self, _io=None, _parent=None, _root=None):
        super(H6020, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(H6020, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class AckReply(ReadWriteKaitaiStruct):
        def __init__(self, protocol, _io=None, _parent=None, _root=None):
            super(H6020.AckReply, self).__init__(_io)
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
            super(H6020.AckReply, self)._write__seq(io)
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

    class BleInfoReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.BleInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.device_id = self._io.read_bytes(8)
            self.firmware = H6020.VersionTripletReply(self._io, self, self._root)
            self.firmware._read()
            self.hardware = H6020.VersionTripletReply(self._io, self, self._root)
            self.hardware._read()
            self.dsp = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.firmware._fetch_instances()
            self.hardware._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.BleInfoReply, self)._write__seq(io)
            self._io.write_bytes(self.device_id)
            self.firmware._write__seq(self._io)
            self.hardware._write__seq(self._io)
            self._io.write_u2le(self.dsp)


        def _check(self):
            if len(self.device_id) != 8:
                raise kaitaistruct.ConsistencyError(u"device_id", 8, len(self.device_id))
            if self.firmware._root != self._root:
                raise kaitaistruct.ConsistencyError(u"firmware", self._root, self.firmware._root)
            if self.firmware._parent != self:
                raise kaitaistruct.ConsistencyError(u"firmware", self, self.firmware._parent)
            if self.hardware._root != self._root:
                raise kaitaistruct.ConsistencyError(u"hardware", self._root, self.hardware._root)
            if self.hardware._parent != self:
                raise kaitaistruct.ConsistencyError(u"hardware", self, self.hardware._parent)
            self._dirty = False


    class BrightnessCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.BrightnessCmd, self).__init__(_io)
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
            super(H6020.BrightnessCmd, self)._write__seq(io)
            self._io.write_u1(self.percent)


        def _check(self):
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, None, u"/types/brightness_cmd/seq/0")
            self._dirty = False


    class BrightnessReply(ReadWriteKaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.BrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class BulkPayload(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H6020.BulkPayload, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.records = []
            i = 0
            while not self._io.is_eof():
                _t_records = H6020.DeviceRecord(self._io, self, self._root)
                try:
                    _t_records._read()
                finally:
                    self.records.append(_t_records)
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.records)):
                pass
                self.records[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H6020.BulkPayload, self)._write__seq(io)
            for i in range(len(self.records)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"records", 0, self._io.size() - self._io.pos())
                self.records[i]._write__seq(self._io)

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"records", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.records)):
                pass
                if self.records[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"records", self._root, self.records[i]._root)
                if self.records[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"records", self, self.records[i]._parent)

            self._dirty = False


    class BulkStatusFrameReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.BulkStatusFrameReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u1()
            _on = self.index
            if _on == 0:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.FirstFrameReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.index
            if _on == 0:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.BulkStatusFrameReply, self)._write__seq(io)
            self._io.write_u1(self.index)
            _on = self.index
            if _on == 0:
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
            _on = self.index
            if _on == 0:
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


    class ColourModeBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.ColourModeBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(standard_status.StandardStatus.ColourMode, self._io.read_u1())
            if not  ((self.mode == standard_status.StandardStatus.ColourMode.scene) or (self.mode == standard_status.StandardStatus.ColourMode.diy) or (self.mode == standard_status.StandardStatus.ColourMode.music) or (self.mode == standard_status.StandardStatus.ColourMode.music_indicator) or (self.mode == standard_status.StandardStatus.ColourMode.whole_static) or (self.mode == standard_status.StandardStatus.ColourMode.static)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.mode, self._io, u"/types/colour_mode_body/seq/0")
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6020.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6020.MusicModeBody(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6020.ModeIndicator(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6020.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6020.StaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6020.ModeIndicator(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes_full()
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
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.ColourModeBody, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    parent.write_bytes(self._raw_mode_body)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 0, parent.size() - parent.pos())
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    parent.write_bytes(self._raw_mode_body)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 0, parent.size() - parent.pos())
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    parent.write_bytes(self._raw_mode_body)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 0, parent.size() - parent.pos())
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    parent.write_bytes(self._raw_mode_body)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 0, parent.size() - parent.pos())
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    parent.write_bytes(self._raw_mode_body)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 0, parent.size() - parent.pos())
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                _io__raw_mode_body = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_mode_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_mode_body=_io__raw_mode_body):
                    self._raw_mode_body = _io__raw_mode_body.to_byte_array()
                    parent.write_bytes(self._raw_mode_body)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(mode_body)", 0, parent.size() - parent.pos())
                _io__raw_mode_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.mode_body._write__seq(_io__raw_mode_body)
            else:
                pass
                self._io.write_bytes(self.mode_body)
                if not self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"mode_body", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.mode == standard_status.StandardStatus.ColourMode.scene) or (self.mode == standard_status.StandardStatus.ColourMode.diy) or (self.mode == standard_status.StandardStatus.ColourMode.music) or (self.mode == standard_status.StandardStatus.ColourMode.music_indicator) or (self.mode == standard_status.StandardStatus.ColourMode.whole_static) or (self.mode == standard_status.StandardStatus.ColourMode.static)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.mode, None, u"/types/colour_mode_body/seq/0")
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.diy:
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
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            else:
                pass
            self._dirty = False


    class ColourModeQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.ColourModeQueryBody, self).__init__(_io)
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
            super(H6020.ColourModeQueryBody, self)._write__seq(io)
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


    class CommandWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(standard_commands.StandardCommands.CommandOp, self._io.read_u1())
            if not  ((self.opcode == standard_commands.StandardCommands.CommandOp.power) or (self.opcode == standard_commands.StandardCommands.CommandOp.brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.multi) or (self.opcode == standard_commands.StandardCommands.CommandOp.gradual) or (self.opcode == standard_commands.StandardCommands.CommandOp.strip_direction) or (self.opcode == standard_commands.StandardCommands.CommandOp.delete_preset) or (self.opcode == standard_commands.StandardCommands.CommandOp.disconnect_speaker) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.BrightnessCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.delete_preset:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.DeletePreset(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.disconnect_speaker:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupCommand(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.FlagCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.PowerCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.strip_direction:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.SwitchCmd(_io__raw_body, self, self._root)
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
            elif _on == standard_commands.StandardCommands.CommandOp.delete_preset:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.disconnect_speaker:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_module:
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
            elif _on == standard_commands.StandardCommands.CommandOp.strip_direction:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.CommandWrite, self)._write__seq(io)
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
            elif _on == standard_commands.StandardCommands.CommandOp.delete_preset:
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
            elif _on == standard_commands.StandardCommands.CommandOp.disconnect_speaker:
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
            if not  ((self.opcode == standard_commands.StandardCommands.CommandOp.power) or (self.opcode == standard_commands.StandardCommands.CommandOp.brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.multi) or (self.opcode == standard_commands.StandardCommands.CommandOp.gradual) or (self.opcode == standard_commands.StandardCommands.CommandOp.strip_direction) or (self.opcode == standard_commands.StandardCommands.CommandOp.delete_preset) or (self.opcode == standard_commands.StandardCommands.CommandOp.disconnect_speaker) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, None, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.delete_preset:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_commands.StandardCommands.CommandOp.disconnect_speaker:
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


    class DeletePreset(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.DeletePreset, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            if not self.kind <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.kind, self._io, u"/types/delete_preset/seq/0")
            if self.kind == 0:
                pass
                self.white = self._io.read_u1()

            self.identifier = self._io.read_bytes((3 if  ((self.kind == 0) and (self.white == 0))  else 2))
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.kind == 0:
                pass



        def _write__seq(self, io=None):
            super(H6020.DeletePreset, self)._write__seq(io)
            self._io.write_u1(self.kind)
            if self.kind == 0:
                pass
                self._io.write_u1(self.white)

            self._io.write_bytes(self.identifier)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.kind <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.kind, None, u"/types/delete_preset/seq/0")
            if self.kind == 0:
                pass

            if len(self.identifier) != (3 if  ((self.kind == 0) and (self.white == 0))  else 2):
                raise kaitaistruct.ConsistencyError(u"identifier", (3 if  ((self.kind == 0) and (self.white == 0))  else 2), len(self.identifier))
            self._dirty = False


    class DetailReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.DetailReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(lamp_reports.LampReports.DetailKind, self._io.read_u1())
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.LightStatusReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.DetailKind.speaker_status:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.SpeakerStatusReply(_io__raw_body, self, self._root)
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
            elif _on == lamp_reports.LampReports.DetailKind.speaker_status:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.DetailReply, self)._write__seq(io)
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
            elif _on == lamp_reports.LampReports.DetailKind.speaker_status:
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
            elif _on == lamp_reports.LampReports.DetailKind.speaker_status:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class DeviceInfoReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.DeviceInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(bulk_status.BulkStatus.DeviceInfoKind, self._io.read_u1())
            _on = self.selector
            if _on == bulk_status.BulkStatus.DeviceInfoKind.ble:
                pass
                self._raw_detail = self._io.read_bytes_full()
                _io__raw_detail = KaitaiStream(BytesIO(self._raw_detail))
                self.detail = H6020.BleInfoReply(_io__raw_detail, self, self._root)
                self.detail._read()
            elif _on == bulk_status.BulkStatus.DeviceInfoKind.wifi:
                pass
                self._raw_detail = self._io.read_bytes_full()
                _io__raw_detail = KaitaiStream(BytesIO(self._raw_detail))
                self.detail = H6020.WifiInfoReply(_io__raw_detail, self, self._root)
                self.detail._read()
            else:
                pass
                self.detail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.selector
            if _on == bulk_status.BulkStatus.DeviceInfoKind.ble:
                pass
                self.detail._fetch_instances()
            elif _on == bulk_status.BulkStatus.DeviceInfoKind.wifi:
                pass
                self.detail._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.DeviceInfoReply, self)._write__seq(io)
            self._io.write_u1(int(self.selector))
            _on = self.selector
            if _on == bulk_status.BulkStatus.DeviceInfoKind.ble:
                pass
                _io__raw_detail = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_detail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_detail=_io__raw_detail):
                    self._raw_detail = _io__raw_detail.to_byte_array()
                    parent.write_bytes(self._raw_detail)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(detail)", 0, parent.size() - parent.pos())
                _io__raw_detail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.detail._write__seq(_io__raw_detail)
            elif _on == bulk_status.BulkStatus.DeviceInfoKind.wifi:
                pass
                _io__raw_detail = KaitaiStream(BytesIO(bytearray(self._io.size() - self._io.pos())))
                self._io.add_child_stream(_io__raw_detail)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - self._io.pos()))
                def handler(parent, _io__raw_detail=_io__raw_detail):
                    self._raw_detail = _io__raw_detail.to_byte_array()
                    parent.write_bytes(self._raw_detail)
                    if not parent.is_eof():
                        raise kaitaistruct.ConsistencyError(u"raw(detail)", 0, parent.size() - parent.pos())
                _io__raw_detail.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.detail._write__seq(_io__raw_detail)
            else:
                pass
                self._io.write_bytes(self.detail)
                if not self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"detail", 0, self._io.size() - self._io.pos())


        def _check(self):
            _on = self.selector
            if _on == bulk_status.BulkStatus.DeviceInfoKind.ble:
                pass
                if self.detail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"detail", self._root, self.detail._root)
                if self.detail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"detail", self, self.detail._parent)
            elif _on == bulk_status.BulkStatus.DeviceInfoKind.wifi:
                pass
                if self.detail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"detail", self._root, self.detail._root)
                if self.detail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"detail", self, self.detail._parent)
            else:
                pass
            self._dirty = False


    class DeviceRecord(ReadWriteKaitaiStruct):

        class Field(IntEnum):
            power = 1
            brightness = 4
            colour_mode = 5
            device_info = 7
            touch_key = 66
            section_chunk = 165
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.DeviceRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(H6020.DeviceRecord.Field, self._io.read_u1())
            self.length = self._io.read_u1()
            _on = self.domain
            if _on == H6020.DeviceRecord.Field.brightness:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6020.DeviceRecord.Field.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.ColourModeBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6020.DeviceRecord.Field.device_info:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.DeviceInfoReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6020.DeviceRecord.Field.power:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6020.DeviceRecord.Field.section_chunk:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.SectionChunk(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6020.DeviceRecord.Field.touch_key:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.TouchKeyReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(self.length)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == H6020.DeviceRecord.Field.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H6020.DeviceRecord.Field.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == H6020.DeviceRecord.Field.device_info:
                pass
                self.body._fetch_instances()
            elif _on == H6020.DeviceRecord.Field.power:
                pass
                self.body._fetch_instances()
            elif _on == H6020.DeviceRecord.Field.section_chunk:
                pass
                self.body._fetch_instances()
            elif _on == H6020.DeviceRecord.Field.touch_key:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.DeviceRecord, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            self._io.write_u1(self.length)
            _on = self.domain
            if _on == H6020.DeviceRecord.Field.brightness:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self.length)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.length))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self.length:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self.length, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == H6020.DeviceRecord.Field.colour_mode:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self.length)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.length))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self.length:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self.length, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == H6020.DeviceRecord.Field.device_info:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self.length)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.length))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self.length:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self.length, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == H6020.DeviceRecord.Field.power:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self.length)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.length))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self.length:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self.length, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == H6020.DeviceRecord.Field.section_chunk:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self.length)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.length))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self.length:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self.length, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == H6020.DeviceRecord.Field.touch_key:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self.length)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.length))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self.length:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self.length, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            else:
                pass
                self._io.write_bytes(self.body)


        def _check(self):
            _on = self.domain
            if _on == H6020.DeviceRecord.Field.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6020.DeviceRecord.Field.colour_mode:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6020.DeviceRecord.Field.device_info:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6020.DeviceRecord.Field.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6020.DeviceRecord.Field.section_chunk:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6020.DeviceRecord.Field.touch_key:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
                if len(self.body) != self.length:
                    raise kaitaistruct.ConsistencyError(u"body", self.length, len(self.body))
            self._dirty = False


    class DiyReply(ReadWriteKaitaiStruct):
        """The reference reads a signed number. Keep its unsigned wire identity for comparison with outgoing selectors."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.DiyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.signed_code = self._io.read_s2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.DiyReply, self)._write__seq(io)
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
            super(H6020.DiySelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.DiySelector, self)._write__seq(io)
            self._io.write_u2le(self.code)


        def _check(self):
            self._dirty = False


    class FirstFrameReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.FirstFrameReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.frame_count = self._io.read_u2le()
            self.final_size = self._io.read_u1()
            self.command = self._io.read_bytes(1)
            if not self.command == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.command, self._io, u"/types/first_frame_reply/seq/2")
            self.discriminator = self._io.read_bytes(1)
            if not self.discriminator == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.discriminator, self._io, u"/types/first_frame_reply/seq/3")
            self.payload = self._io.read_bytes(12)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.FirstFrameReply, self)._write__seq(io)
            self._io.write_u2le(self.frame_count)
            self._io.write_u1(self.final_size)
            self._io.write_bytes(self.command)
            self._io.write_bytes(self.discriminator)
            self._io.write_bytes(self.payload)


        def _check(self):
            if len(self.command) != 1:
                raise kaitaistruct.ConsistencyError(u"command", 1, len(self.command))
            if not self.command == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.command, None, u"/types/first_frame_reply/seq/2")
            if len(self.discriminator) != 1:
                raise kaitaistruct.ConsistencyError(u"discriminator", 1, len(self.discriminator))
            if not self.discriminator == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.discriminator, None, u"/types/first_frame_reply/seq/3")
            if len(self.payload) != 12:
                raise kaitaistruct.ConsistencyError(u"payload", 12, len(self.payload))
            self._dirty = False


    class FlagCmd(ReadWriteKaitaiStruct):
        """Boolean register body; byte 0 carries 0 or 1 and the remaining bytes are zero."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.FlagCmd, self).__init__(_io)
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
            super(H6020.FlagCmd, self)._write__seq(io)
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
        """Only the first byte is the value."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.FlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.FlagReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Graffiti(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.Graffiti, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.background = shared_values.SharedValues.Rgb(self._io)
            self.background._read()
            self.brightness = self._io.read_u1()
            self.group_mode = KaitaiStream.resolve_enum(shared_values.SharedValues.DrawingMode, self._io.read_u1())
            self.top = H6020.LayerGroup(self.outer_capacity, self._io, self, self._root)
            self.top._read()
            self.middle = H6020.LayerGroup(int(H6020.RasterCapacity.middle), self._io, self, self._root)
            self.middle._read()
            self.bottom = H6020.LayerGroup(self.outer_capacity, self._io, self, self._root)
            self.bottom._read()
            self.remainder = self._io.read_bytes_full()
            _ = self.remainder
            if not len(_) == 0:
                raise kaitaistruct.ValidationExprError(self.remainder, self._io, u"/types/graffiti/seq/6")
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.background._fetch_instances()
            self.top._fetch_instances()
            self.middle._fetch_instances()
            self.bottom._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.Graffiti, self)._write__seq(io)
            self.background._write__seq(self._io)
            self._io.write_u1(self.brightness)
            self._io.write_u1(int(self.group_mode))
            self.top._write__seq(self._io)
            self.middle._write__seq(self._io)
            self.bottom._write__seq(self._io)
            self._io.write_bytes(self.remainder)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"remainder", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.top._root != self._root:
                raise kaitaistruct.ConsistencyError(u"top", self._root, self.top._root)
            if self.top._parent != self:
                raise kaitaistruct.ConsistencyError(u"top", self, self.top._parent)
            if self.top.capacity != self.outer_capacity:
                raise kaitaistruct.ConsistencyError(u"top", self.outer_capacity, self.top.capacity)
            if self.middle._root != self._root:
                raise kaitaistruct.ConsistencyError(u"middle", self._root, self.middle._root)
            if self.middle._parent != self:
                raise kaitaistruct.ConsistencyError(u"middle", self, self.middle._parent)
            if self.middle.capacity != int(H6020.RasterCapacity.middle):
                raise kaitaistruct.ConsistencyError(u"middle", int(H6020.RasterCapacity.middle), self.middle.capacity)
            if self.bottom._root != self._root:
                raise kaitaistruct.ConsistencyError(u"bottom", self._root, self.bottom._root)
            if self.bottom._parent != self:
                raise kaitaistruct.ConsistencyError(u"bottom", self, self.bottom._parent)
            if self.bottom.capacity != self.outer_capacity:
                raise kaitaistruct.ConsistencyError(u"bottom", self.outer_capacity, self.bottom.capacity)
            _ = self.remainder
            if not len(_) == 0:
                raise kaitaistruct.ValidationExprError(self.remainder, None, u"/types/graffiti/seq/6")
            self._dirty = False

        @property
        def outer_capacity(self):
            if hasattr(self, '_m_outer_capacity'):
                return self._m_outer_capacity

            self._m_outer_capacity = (int(H6020.RasterCapacity.outer) if self.group_mode == shared_values.SharedValues.DrawingMode.mixed else 0)
            return getattr(self, '_m_outer_capacity', None)

        def _invalidate_outer_capacity(self):
            del self._m_outer_capacity

    class GraffitiEffectPayload(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.GraffitiEffectPayload, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_bytes(1)
            if not self.kind == b"\x16":
                raise kaitaistruct.ValidationNotEqualError(b"\x16", self.kind, self._io, u"/types/graffiti_effect_payload/seq/0")
            self._raw_body = self._io.read_bytes_full()
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H6020.Graffiti(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.GraffitiEffectPayload, self)._write__seq(io)
            self._io.write_bytes(self.kind)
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


        def _check(self):
            if len(self.kind) != 1:
                raise kaitaistruct.ConsistencyError(u"kind", 1, len(self.kind))
            if not self.kind == b"\x16":
                raise kaitaistruct.ValidationNotEqualError(b"\x16", self.kind, None, u"/types/graffiti_effect_payload/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class LampReportsBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.LampReportsBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.LampReportsBrightnessReply, self)._write__seq(io)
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
            super(H6020.LampReportsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.report = KaitaiStream.resolve_enum(lamp_reports.LampReports.Report, self._io.read_u1())
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail) or (self.report == lamp_reports.LampReports.Report.dreamview)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, self._io, u"/types/lamp_reports_reply/seq/0")
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.DetailReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupReport(_io__raw_body, self, self._root)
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
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.LampReportsReply, self)._write__seq(io)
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
            else:
                pass
                self._io.write_bytes(self.body)
                if not self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"body", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail) or (self.report == lamp_reports.LampReports.Report.dreamview)) :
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
            else:
                pass
            self._dirty = False


    class Layer(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.Layer, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_record = self._io.read_u2le()
            self._raw_record = self._io.read_bytes(self.len_record)
            _io__raw_record = KaitaiStream(BytesIO(self._raw_record))
            self.record = H6020.LayerRecord(_io__raw_record, self, self._root)
            self.record._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.record._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.Layer, self)._write__seq(io)
            self._io.write_u2le(self.len_record)
            _io__raw_record = KaitaiStream(BytesIO(bytearray(self.len_record)))
            self._io.add_child_stream(_io__raw_record)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_record))
            def handler(parent, _io__raw_record=_io__raw_record):
                self._raw_record = _io__raw_record.to_byte_array()
                if len(self._raw_record) != self.len_record:
                    raise kaitaistruct.ConsistencyError(u"raw(record)", self.len_record, len(self._raw_record))
                parent.write_bytes(self._raw_record)
            _io__raw_record.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.record._write__seq(_io__raw_record)


        def _check(self):
            if self.record._root != self._root:
                raise kaitaistruct.ConsistencyError(u"record", self._root, self.record._root)
            if self.record._parent != self:
                raise kaitaistruct.ConsistencyError(u"record", self, self.record._parent)
            self._dirty = False


    class LayerGroup(ReadWriteKaitaiStruct):
        def __init__(self, capacity, _io=None, _parent=None, _root=None):
            super(H6020.LayerGroup, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.capacity = capacity

        def _read(self):
            self.num_layers = self._io.read_u1()
            if not self.num_layers <= self.capacity:
                raise kaitaistruct.ValidationGreaterThanError(self.capacity, self.num_layers, self._io, u"/types/layer_group/seq/0")
            self.layers = []
            for i in range(self.num_layers):
                _t_layers = H6020.Layer(self._io, self, self._root)
                try:
                    _t_layers._read()
                finally:
                    self.layers.append(_t_layers)

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.layers)):
                pass
                self.layers[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H6020.LayerGroup, self)._write__seq(io)
            self._io.write_u1(self.num_layers)
            for i in range(len(self.layers)):
                pass
                self.layers[i]._write__seq(self._io)



        def _check(self):
            if not self.num_layers <= self.capacity:
                raise kaitaistruct.ValidationGreaterThanError(self.capacity, self.num_layers, None, u"/types/layer_group/seq/0")
            if len(self.layers) != self.num_layers:
                raise kaitaistruct.ConsistencyError(u"layers", self.num_layers, len(self.layers))
            for i in range(len(self.layers)):
                pass
                if self.layers[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"layers", self._root, self.layers[i]._root)
                if self.layers[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"layers", self, self.layers[i]._parent)

            self._dirty = False


    class LayerRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.LayerRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(H6020.DrawingTarget, self._io.read_u1())
            if not isinstance(self.kind, H6020.DrawingTarget):
                raise kaitaistruct.ValidationNotInEnumError(self.kind, self._io, u"/types/layer_record/seq/0")
            self.len_image = self._io.read_u2le()
            if not self.len_image == self._io.size() - 11:
                raise kaitaistruct.ValidationNotEqualError(self._io.size() - 11, self.len_image, self._io, u"/types/layer_record/seq/1")
            self.image = self._io.read_bytes(self.len_image)
            self.action = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.brightness = self._io.read_u1()
            self.ordinal = self._io.read_u1()
            self.duration = self._io.read_u2le()
            self.transitions = self._io.read_bytes(2)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.LayerRecord, self)._write__seq(io)
            self._io.write_u1(int(self.kind))
            self._io.write_u2le(self.len_image)
            self._io.write_bytes(self.image)
            self._io.write_u1(self.action)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.brightness)
            self._io.write_u1(self.ordinal)
            self._io.write_u2le(self.duration)
            self._io.write_bytes(self.transitions)


        def _check(self):
            if not isinstance(self.kind, H6020.DrawingTarget):
                raise kaitaistruct.ValidationNotInEnumError(self.kind, None, u"/types/layer_record/seq/0")
            if len(self.image) != self.len_image:
                raise kaitaistruct.ConsistencyError(u"image", self.len_image, len(self.image))
            if len(self.transitions) != 2:
                raise kaitaistruct.ConsistencyError(u"transitions", 2, len(self.transitions))
            self._dirty = False


    class LightStatusReply(ReadWriteKaitaiStruct):
        """The light and the base switch separately; the lamp is on while either is."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.LightStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.light = self._io.read_u1()
            self.base = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.LightStatusReply, self)._write__seq(io)
            self._io.write_u1(self.light)
            self._io.write_u1(self.base)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def is_on(self):
            if hasattr(self, '_m_is_on'):
                return self._m_is_on

            self._m_is_on =  ((self.part_0) or (self.part_1)) 
            return getattr(self, '_m_is_on', None)

        def _invalidate_is_on(self):
            del self._m_is_on
        @property
        def part_0(self):
            if hasattr(self, '_m_part_0'):
                return self._m_part_0

            self._m_part_0 = self.light == 1
            return getattr(self, '_m_part_0', None)

        def _invalidate_part_0(self):
            del self._m_part_0
        @property
        def part_1(self):
            if hasattr(self, '_m_part_1'):
                return self._m_part_1

            self._m_part_1 = self.base == 1
            return getattr(self, '_m_part_1', None)

        def _invalidate_part_1(self):
            del self._m_part_1

    class MatrixMotion(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MatrixMotion, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u2le()
            self.motion = KaitaiStream.resolve_enum(H6020.Effect, self._io.read_u1())
            if not isinstance(self.motion, H6020.Effect):
                raise kaitaistruct.ValidationNotInEnumError(self.motion, self._io, u"/types/matrix_motion/seq/1")
            self.speed = self._io.read_u1()
            if self.has_direction:
                pass
                self.direction = KaitaiStream.resolve_enum(H6020.Movement, self._io.read_u1())

            if self.has_shape:
                pass
                self.shape = KaitaiStream.resolve_enum(H6020.Outline, self._io.read_u1())

            if self.has_reserved:
                pass
                self.reserved = self._io.read_bytes(2)
                if not self.reserved == b"\x00\x00":
                    raise kaitaistruct.ValidationNotEqualError(b"\x00\x00", self.reserved, self._io, u"/types/matrix_motion/seq/5")

            if self.has_width:
                pass
                self.width = self._io.read_u1()

            if self.has_cube:
                pass
                self.cube = self._io.read_u1()

            if self.has_count:
                pass
                self.count = self._io.read_u1()

            if self.has_ball:
                pass
                self.ball_setting = self._io.read_bytes(1)
                if not self.ball_setting == b"\x03":
                    raise kaitaistruct.ValidationNotEqualError(b"\x03", self.ball_setting, self._io, u"/types/matrix_motion/seq/9")

            if self.has_ball:
                pass
                self.trail = self._io.read_u1()

            if self.has_ripple:
                pass
                self.ripple_settings = self._io.read_bytes(2)
                if not self.ripple_settings == b"\x01\x01":
                    raise kaitaistruct.ValidationNotEqualError(b"\x01\x01", self.ripple_settings, self._io, u"/types/matrix_motion/seq/11")

            if self.has_mode:
                pass
                self.mode = self._io.read_bytes(1)
                if not self.mode == b"\x00":
                    raise kaitaistruct.ValidationNotEqualError(b"\x00", self.mode, self._io, u"/types/matrix_motion/seq/12")

            if self.has_kaleidoscope_mode:
                pass
                self.kaleidoscope_mode = self._io.read_bytes(1)
                if not self.kaleidoscope_mode == b"\x01":
                    raise kaitaistruct.ValidationNotEqualError(b"\x01", self.kaleidoscope_mode, self._io, u"/types/matrix_motion/seq/13")

            if self.has_background:
                pass
                self.background = shared_values.SharedValues.Rgb(self._io)
                self.background._read()

            self.num_colours = self._io.read_u1()
            self.colours = []
            for i in range(self.num_colours):
                _t_colours = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_colours._read()
                finally:
                    self.colours.append(_t_colours)

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_direction:
                pass

            if self.has_shape:
                pass

            if self.has_reserved:
                pass

            if self.has_width:
                pass

            if self.has_cube:
                pass

            if self.has_count:
                pass

            if self.has_ball:
                pass

            if self.has_ball:
                pass

            if self.has_ripple:
                pass

            if self.has_mode:
                pass

            if self.has_kaleidoscope_mode:
                pass

            if self.has_background:
                pass
                self.background._fetch_instances()

            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H6020.MatrixMotion, self)._write__seq(io)
            self._io.write_u2le(self.len_body)
            self._io.write_u1(int(self.motion))
            self._io.write_u1(self.speed)
            if self.has_direction:
                pass
                self._io.write_u1(int(self.direction))

            if self.has_shape:
                pass
                self._io.write_u1(int(self.shape))

            if self.has_reserved:
                pass
                self._io.write_bytes(self.reserved)

            if self.has_width:
                pass
                self._io.write_u1(self.width)

            if self.has_cube:
                pass
                self._io.write_u1(self.cube)

            if self.has_count:
                pass
                self._io.write_u1(self.count)

            if self.has_ball:
                pass
                self._io.write_bytes(self.ball_setting)

            if self.has_ball:
                pass
                self._io.write_u1(self.trail)

            if self.has_ripple:
                pass
                self._io.write_bytes(self.ripple_settings)

            if self.has_mode:
                pass
                self._io.write_bytes(self.mode)

            if self.has_kaleidoscope_mode:
                pass
                self._io.write_bytes(self.kaleidoscope_mode)

            if self.has_background:
                pass
                self.background._write__seq(self._io)

            self._io.write_u1(self.num_colours)
            for i in range(len(self.colours)):
                pass
                self.colours[i]._write__seq(self._io)



        def _check(self):
            if not isinstance(self.motion, H6020.Effect):
                raise kaitaistruct.ValidationNotInEnumError(self.motion, None, u"/types/matrix_motion/seq/1")
            if self.has_direction:
                pass

            if self.has_shape:
                pass

            if self.has_reserved:
                pass
                if len(self.reserved) != 2:
                    raise kaitaistruct.ConsistencyError(u"reserved", 2, len(self.reserved))
                if not self.reserved == b"\x00\x00":
                    raise kaitaistruct.ValidationNotEqualError(b"\x00\x00", self.reserved, None, u"/types/matrix_motion/seq/5")

            if self.has_width:
                pass

            if self.has_cube:
                pass

            if self.has_count:
                pass

            if self.has_ball:
                pass
                if len(self.ball_setting) != 1:
                    raise kaitaistruct.ConsistencyError(u"ball_setting", 1, len(self.ball_setting))
                if not self.ball_setting == b"\x03":
                    raise kaitaistruct.ValidationNotEqualError(b"\x03", self.ball_setting, None, u"/types/matrix_motion/seq/9")

            if self.has_ball:
                pass

            if self.has_ripple:
                pass
                if len(self.ripple_settings) != 2:
                    raise kaitaistruct.ConsistencyError(u"ripple_settings", 2, len(self.ripple_settings))
                if not self.ripple_settings == b"\x01\x01":
                    raise kaitaistruct.ValidationNotEqualError(b"\x01\x01", self.ripple_settings, None, u"/types/matrix_motion/seq/11")

            if self.has_mode:
                pass
                if len(self.mode) != 1:
                    raise kaitaistruct.ConsistencyError(u"mode", 1, len(self.mode))
                if not self.mode == b"\x00":
                    raise kaitaistruct.ValidationNotEqualError(b"\x00", self.mode, None, u"/types/matrix_motion/seq/12")

            if self.has_kaleidoscope_mode:
                pass
                if len(self.kaleidoscope_mode) != 1:
                    raise kaitaistruct.ConsistencyError(u"kaleidoscope_mode", 1, len(self.kaleidoscope_mode))
                if not self.kaleidoscope_mode == b"\x01":
                    raise kaitaistruct.ValidationNotEqualError(b"\x01", self.kaleidoscope_mode, None, u"/types/matrix_motion/seq/13")

            if self.has_background:
                pass

            if len(self.colours) != self.num_colours:
                raise kaitaistruct.ConsistencyError(u"colours", self.num_colours, len(self.colours))
            for i in range(len(self.colours)):
                pass

            self._dirty = False

        @property
        def body_size(self):
            if hasattr(self, '_m_body_size'):
                return self._m_body_size

            self._m_body_size = ((((((((((3 + int(self.has_direction)) + int(self.has_shape)) + int(self.has_width)) + int(self.has_cube)) + int(self.has_count)) + (len(self.reserved) if self.has_reserved else 0)) + (len(self.ball_setting) + 1 if self.has_ball else 0)) + (len(self.ripple_settings) if self.has_ripple else 0)) + (len(self.mode) if self.has_mode else 0)) + (len(self.kaleidoscope_mode) if self.has_kaleidoscope_mode else 0)) + (self.num_colours + int(self.has_background)) * 3
            return getattr(self, '_m_body_size', None)

        def _invalidate_body_size(self):
            del self._m_body_size
        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = 2 + self.len_body
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size
        @property
        def has_background(self):
            if hasattr(self, '_m_has_background'):
                return self._m_has_background

            self._m_has_background =  ((self.motion == H6020.Effect.hopping) or (self.motion == H6020.Effect.fireworks) or (self.motion == H6020.Effect.ripple) or (self.motion == H6020.Effect.bouncing_ball) or (self.motion == H6020.Effect.snake)) 
            return getattr(self, '_m_has_background', None)

        def _invalidate_has_background(self):
            del self._m_has_background
        @property
        def has_ball(self):
            if hasattr(self, '_m_has_ball'):
                return self._m_has_ball

            self._m_has_ball = self.motion == H6020.Effect.bouncing_ball
            return getattr(self, '_m_has_ball', None)

        def _invalidate_has_ball(self):
            del self._m_has_ball
        @property
        def has_count(self):
            if hasattr(self, '_m_has_count'):
                return self._m_has_count

            self._m_has_count =  ((self.has_ball) or (self.motion == H6020.Effect.snake)) 
            return getattr(self, '_m_has_count', None)

        def _invalidate_has_count(self):
            del self._m_has_count
        @property
        def has_cube(self):
            if hasattr(self, '_m_has_cube'):
                return self._m_has_cube

            self._m_has_cube = self.motion == H6020.Effect.candy_crush
            return getattr(self, '_m_has_cube', None)

        def _invalidate_has_cube(self):
            del self._m_has_cube
        @property
        def has_direction(self):
            if hasattr(self, '_m_has_direction'):
                return self._m_has_direction

            self._m_has_direction =  ((self.has_shape) or (self.motion == H6020.Effect.dream) or (self.motion == H6020.Effect.smudge) or (self.motion == H6020.Effect.flexing) or (self.motion == H6020.Effect.stacking) or (self.motion == H6020.Effect.alternate) or (self.motion == H6020.Effect.alternate_shape) or (self.motion == H6020.Effect.stripes)) 
            return getattr(self, '_m_has_direction', None)

        def _invalidate_has_direction(self):
            del self._m_has_direction
        @property
        def has_kaleidoscope_mode(self):
            if hasattr(self, '_m_has_kaleidoscope_mode'):
                return self._m_has_kaleidoscope_mode

            self._m_has_kaleidoscope_mode = self.motion == H6020.Effect.kaleidoscope
            return getattr(self, '_m_has_kaleidoscope_mode', None)

        def _invalidate_has_kaleidoscope_mode(self):
            del self._m_has_kaleidoscope_mode
        @property
        def has_mode(self):
            if hasattr(self, '_m_has_mode'):
                return self._m_has_mode

            self._m_has_mode =  ((self.motion == H6020.Effect.flexing) or (self.motion == H6020.Effect.flexing_shape) or (self.motion == H6020.Effect.stacking) or (self.motion == H6020.Effect.stacking_shape)) 
            return getattr(self, '_m_has_mode', None)

        def _invalidate_has_mode(self):
            del self._m_has_mode
        @property
        def has_reserved(self):
            if hasattr(self, '_m_has_reserved'):
                return self._m_has_reserved

            self._m_has_reserved = self.motion == H6020.Effect.flexing_shape
            return getattr(self, '_m_has_reserved', None)

        def _invalidate_has_reserved(self):
            del self._m_has_reserved
        @property
        def has_ripple(self):
            if hasattr(self, '_m_has_ripple'):
                return self._m_has_ripple

            self._m_has_ripple = self.motion == H6020.Effect.ripple
            return getattr(self, '_m_has_ripple', None)

        def _invalidate_has_ripple(self):
            del self._m_has_ripple
        @property
        def has_shape(self):
            if hasattr(self, '_m_has_shape'):
                return self._m_has_shape

            self._m_has_shape =  ((self.motion == H6020.Effect.flexing_shape) or (self.motion == H6020.Effect.kaleidoscope) or (self.motion == H6020.Effect.stacking_shape)) 
            return getattr(self, '_m_has_shape', None)

        def _invalidate_has_shape(self):
            del self._m_has_shape
        @property
        def has_width(self):
            if hasattr(self, '_m_has_width'):
                return self._m_has_width

            self._m_has_width =  ((self.motion == H6020.Effect.kaleidoscope) or (self.motion == H6020.Effect.stacking) or (self.motion == H6020.Effect.stacking_shape) or (self.motion == H6020.Effect.stripes)) 
            return getattr(self, '_m_has_width', None)

        def _invalidate_has_width(self):
            del self._m_has_width

    class ModeIndicator(ReadWriteKaitaiStruct):
        """Selects the mode without reporting a colour or music code."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.ModeIndicator, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.ModeIndicator, self)._write__seq(io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Multi(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(standard_commands.StandardCommands.MultiSub, self._io.read_u1())
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.static)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6020.DiySelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6020.MusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6020.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6020.StaticCmd(_io__raw_sub_body, self, self._root)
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
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.Multi, self)._write__seq(io)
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
            else:
                pass
                self._io.write_bytes(self.sub_body)


        def _check(self):
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.static)) :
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
            else:
                pass
                if len(self.sub_body) != 16:
                    raise kaitaistruct.ConsistencyError(u"sub_body", 16, len(self.sub_body))
            self._dirty = False


    class MusicBackground(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicBackground, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.base_colour = shared_values.SharedValues.Rgb(self._io)
            self.base_colour._read()
            self.relative_brightness = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.base_colour._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.MusicBackground, self)._write__seq(io)
            self.base_colour._write__seq(self._io)
            self._io.write_u1(self.relative_brightness)


        def _check(self):
            self._dirty = False


    class MusicBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H6020.MusicMode, self._io.read_u1())
            if not isinstance(self.mode, H6020.MusicMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/music_body/seq/0")
            self.num_palette = self._io.read_u1()
            if not self.num_palette >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.num_palette, self._io, u"/types/music_body/seq/1")
            if not self.num_palette <= 8:
                raise kaitaistruct.ValidationGreaterThanError(8, self.num_palette, self._io, u"/types/music_body/seq/1")
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            _on = self.mode
            if _on == H6020.MusicMode.beat_a:
                pass
                self.tail = H6020.MusicStyle(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.beat_b:
                pass
                self.tail = H6020.MusicStyle(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.bloom:
                pass
                self.tail = H6020.MusicBackground(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.color_painting:
                pass
                self.tail = H6020.MusicPainting(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.dandelion:
                pass
                self.tail = H6020.MusicDandelion(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.drifting:
                pass
                self.tail = H6020.MusicBackground(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.gridding:
                pass
                self.tail = H6020.MusicBackground(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.hopping:
                pass
                self.tail = H6020.MusicBackground(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.meteor_shower:
                pass
                self.tail = H6020.MusicBackground(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.rhythm:
                pass
                self.tail = H6020.MusicStyle(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.ripple:
                pass
                self.tail = H6020.MusicBackground(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.separation:
                pass
                self.tail = H6020.MusicSeparation(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.sky:
                pass
                self.tail = H6020.MusicSky(self._io, self, self._root)
                self.tail._read()
            elif _on == H6020.MusicMode.windmill:
                pass
                self.tail = H6020.MusicWindmill(self._io, self, self._root)
                self.tail._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            _on = self.mode
            if _on == H6020.MusicMode.beat_a:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.beat_b:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.bloom:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.color_painting:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.dandelion:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.drifting:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.gridding:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.hopping:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.meteor_shower:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.rhythm:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.ripple:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.separation:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.sky:
                pass
                self.tail._fetch_instances()
            elif _on == H6020.MusicMode.windmill:
                pass
                self.tail._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.MusicBody, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            _on = self.mode
            if _on == H6020.MusicMode.beat_a:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.beat_b:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.bloom:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.color_painting:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.dandelion:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.drifting:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.gridding:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.hopping:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.meteor_shower:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.rhythm:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.ripple:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.separation:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.sky:
                pass
                self.tail._write__seq(self._io)
            elif _on == H6020.MusicMode.windmill:
                pass
                self.tail._write__seq(self._io)


        def _check(self):
            if not isinstance(self.mode, H6020.MusicMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/music_body/seq/0")
            if not self.num_palette >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.num_palette, None, u"/types/music_body/seq/1")
            if not self.num_palette <= 8:
                raise kaitaistruct.ValidationGreaterThanError(8, self.num_palette, None, u"/types/music_body/seq/1")
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            _on = self.mode
            if _on == H6020.MusicMode.beat_a:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.beat_b:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.bloom:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.color_painting:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.dandelion:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.drifting:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.gridding:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.hopping:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.meteor_shower:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.rhythm:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.ripple:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.separation:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.sky:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H6020.MusicMode.windmill:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            self._dirty = False


    class MusicDandelion(ReadWriteKaitaiStruct):
        """Firmware before 1.00.25 has no background, so its upload ends after the two switches."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicDandelion, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.direction = KaitaiStream.resolve_enum(H6020.MusicVertical, self._io.read_u1())
            if not isinstance(self.direction, H6020.MusicVertical):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, self._io, u"/types/music_dandelion/seq/0")
            self.colourful_effect = self._io.read_u1()
            if not self.colourful_effect <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.colourful_effect, self._io, u"/types/music_dandelion/seq/1")
            if self.has_background:
                pass
                self.base_colour = shared_values.SharedValues.Rgb(self._io)
                self.base_colour._read()

            if self.has_background:
                pass
                self.relative_brightness = self._io.read_u1()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_background:
                pass
                self.base_colour._fetch_instances()

            if self.has_background:
                pass



        def _write__seq(self, io=None):
            super(H6020.MusicDandelion, self)._write__seq(io)
            self._io.write_u1(int(self.direction))
            self._io.write_u1(self.colourful_effect)
            if self.has_background:
                pass
                self.base_colour._write__seq(self._io)

            if self.has_background:
                pass
                self._io.write_u1(self.relative_brightness)



        def _check(self):
            if not isinstance(self.direction, H6020.MusicVertical):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, None, u"/types/music_dandelion/seq/0")
            if not self.colourful_effect <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.colourful_effect, None, u"/types/music_dandelion/seq/1")
            self._dirty = False

        @property
        def has_background(self):
            if hasattr(self, '_m_has_background'):
                return self._m_has_background

            self._m_has_background = self._io.size() - self._io.pos() >= 4
            return getattr(self, '_m_has_background', None)

        def _invalidate_has_background(self):
            del self._m_has_background

    class MusicGroupCommand(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupCommand, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview_module.DreamviewModule.Selector, self._io.read_u1())
            if not  ((self.setting == dreamview_module.DreamviewModule.Selector.switch) or (self.setting == dreamview_module.DreamviewModule.Selector.brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.same_brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.members)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, self._io, u"/types/music_group_command/seq/0")
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupLevel(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupConnection(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupFlag(_io__raw_body, self, self._root)
                self.body._read()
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
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.MusicGroupCommand, self)._write__seq(io)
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
            else:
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


        def _check(self):
            if not  ((self.setting == dreamview_module.DreamviewModule.Selector.switch) or (self.setting == dreamview_module.DreamviewModule.Selector.brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.same_brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.members)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/music_group_command/seq/0")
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
            else:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class MusicGroupConnection(ReadWriteKaitaiStruct):
        """Connects or disconnects one member, numbered from 0 in group order."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupConnection, self).__init__(_io)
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
            super(H6020.MusicGroupConnection, self)._write__seq(io)
            self._io.write_u1(self.member)
            self._io.write_u1(self.connected)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MusicGroupConnections(ReadWriteKaitaiStruct):
        """One byte per member slot, in group order; zero means not connected."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupConnections, self).__init__(_io)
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
            super(H6020.MusicGroupConnections, self)._write__seq(io)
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


    class MusicGroupFlag(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupFlag, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.MusicGroupFlag, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MusicGroupLevel(ReadWriteKaitaiStruct):
        """Sets one position's brightness; position 0 is the lamp itself, or the whole group with one brightness."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupLevel, self).__init__(_io)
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
            super(H6020.MusicGroupLevel, self)._write__seq(io)
            self._io.write_u1(self.level)
            self._io.write_u1(self.position)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MusicGroupLevels(ReadWriteKaitaiStruct):
        """Brightness by position; position 0 is the lamp itself, then each member in group order."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupLevels, self).__init__(_io)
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
            super(H6020.MusicGroupLevels, self)._write__seq(io)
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


    class MusicGroupQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview_module.DreamviewModule.Selector, self._io.read_u1())
            if not  ((self.setting == dreamview_module.DreamviewModule.Selector.switch) or (self.setting == dreamview_module.DreamviewModule.Selector.brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.same_brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.members)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, self._io, u"/types/music_group_query/seq/0")
            self.zeros = []
            i = 0
            while not self._io.is_eof():
                self.zeros.append(self._io.read_u1())
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], self._io, u"/types/music_group_query/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



        def _write__seq(self, io=None):
            super(H6020.MusicGroupQuery, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            for i in range(len(self.zeros)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.zeros[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"zeros", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.setting == dreamview_module.DreamviewModule.Selector.switch) or (self.setting == dreamview_module.DreamviewModule.Selector.brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.same_brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.members)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/music_group_query/seq/0")
            for i in range(len(self.zeros)):
                pass
                if not self.zeros[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/music_group_query/seq/1")

            self._dirty = False


    class MusicGroupReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(dreamview_module.DreamviewModule.Selector, self._io.read_u1())
            if not  ((self.setting == dreamview_module.DreamviewModule.Selector.switch) or (self.setting == dreamview_module.DreamviewModule.Selector.brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.same_brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.members)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, self._io, u"/types/music_group_reply/seq/0")
            _on = self.setting
            if _on == dreamview_module.DreamviewModule.Selector.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupLevels(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupConnections(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupFlag(_io__raw_body, self, self._root)
                self.body._read()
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
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.MusicGroupReply, self)._write__seq(io)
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
            else:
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


        def _check(self):
            if not  ((self.setting == dreamview_module.DreamviewModule.Selector.switch) or (self.setting == dreamview_module.DreamviewModule.Selector.brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.same_brightness) or (self.setting == dreamview_module.DreamviewModule.Selector.members)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.setting, None, u"/types/music_group_reply/seq/0")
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
            else:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class MusicGroupReport(ReadWriteKaitaiStruct):
        """The group was switched on or off elsewhere."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicGroupReport, self).__init__(_io)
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
            super(H6020.MusicGroupReport, self)._write__seq(io)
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


    class MusicModeBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicModeBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = self._io.read_u1()
            self.raw_sensitivity = self._io.read_u1()
            if self.mode_id == 254:
                pass
                self.subcode = self._io.read_u2le()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.mode_id == 254:
                pass



        def _write__seq(self, io=None):
            super(H6020.MusicModeBody, self)._write__seq(io)
            self._io.write_u1(self.mode_id)
            self._io.write_u1(self.raw_sensitivity)
            if self.mode_id == 254:
                pass
                self._io.write_u2le(self.subcode)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.mode_id == 254:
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

    class MusicPainting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicPainting, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.reserved = self._io.read_u1()
            if not self.reserved == 0:
                raise kaitaistruct.ValidationNotEqualError(0, self.reserved, self._io, u"/types/music_painting/seq/0")
            self.base_colour = shared_values.SharedValues.Rgb(self._io)
            self.base_colour._read()
            self.relative_brightness = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.base_colour._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.MusicPainting, self)._write__seq(io)
            self._io.write_u1(self.reserved)
            self.base_colour._write__seq(self._io)
            self._io.write_u1(self.relative_brightness)


        def _check(self):
            if not self.reserved == 0:
                raise kaitaistruct.ValidationNotEqualError(0, self.reserved, None, u"/types/music_painting/seq/0")
            self._dirty = False


    class MusicSelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H6020.MusicMode, self._io.read_u1())
            if not isinstance(self.mode, H6020.MusicMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/music_selector/seq/0")
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/music_selector/seq/1")
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/music_selector/seq/2")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6020.MusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.sensitivity)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.mode, H6020.MusicMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/music_selector/seq/0")
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, None, u"/types/music_selector/seq/1")
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/music_selector/seq/2")

            self._dirty = False


    class MusicSeparation(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicSeparation, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.gradient = self._io.read_u1()
            if not self.gradient <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.gradient, self._io, u"/types/music_separation/seq/0")
            self.direction = KaitaiStream.resolve_enum(H6020.MusicSpread, self._io.read_u1())
            if not isinstance(self.direction, H6020.MusicSpread):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, self._io, u"/types/music_separation/seq/1")
            self.reserved = self._io.read_u1()
            if not self.reserved == 0:
                raise kaitaistruct.ValidationNotEqualError(0, self.reserved, self._io, u"/types/music_separation/seq/2")
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.MusicSeparation, self)._write__seq(io)
            self._io.write_u1(self.gradient)
            self._io.write_u1(int(self.direction))
            self._io.write_u1(self.reserved)
            self._io.write_u1(self.speed)


        def _check(self):
            if not self.gradient <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.gradient, None, u"/types/music_separation/seq/0")
            if not isinstance(self.direction, H6020.MusicSpread):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, None, u"/types/music_separation/seq/1")
            if not self.reserved == 0:
                raise kaitaistruct.ValidationNotEqualError(0, self.reserved, None, u"/types/music_separation/seq/2")
            self._dirty = False


    class MusicSky(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicSky, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.base_colour = shared_values.SharedValues.Rgb(self._io)
            self.base_colour._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.base_colour._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.MusicSky, self)._write__seq(io)
            self.base_colour._write__seq(self._io)


        def _check(self):
            self._dirty = False


    class MusicStyle(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicStyle, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.style = self._io.read_u1()
            if not self.style <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.style, self._io, u"/types/music_style/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.MusicStyle, self)._write__seq(io)
            self._io.write_u1(self.style)


        def _check(self):
            if not self.style <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.style, None, u"/types/music_style/seq/0")
            self._dirty = False


    class MusicWindmill(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.MusicWindmill, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.direction = KaitaiStream.resolve_enum(H6020.MusicRotation, self._io.read_u1())
            if not isinstance(self.direction, H6020.MusicRotation):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, self._io, u"/types/music_windmill/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.MusicWindmill, self)._write__seq(io)
            self._io.write_u1(int(self.direction))


        def _check(self):
            if not isinstance(self.direction, H6020.MusicRotation):
                raise kaitaistruct.ValidationNotInEnumError(self.direction, None, u"/types/music_windmill/seq/0")
            self._dirty = False


    class NativeEffect(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.NativeEffect, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_effect = self._io.read_u2le()
            self._raw_effect = self._io.read_bytes(self.len_effect)
            _io__raw_effect = KaitaiStream(BytesIO(self._raw_effect))
            self.effect = H6020.SceneEffectPayload(_io__raw_effect, self, self._root)
            self.effect._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.effect._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.NativeEffect, self)._write__seq(io)
            self._io.write_u2le(self.len_effect)
            _io__raw_effect = KaitaiStream(BytesIO(bytearray(self.len_effect)))
            self._io.add_child_stream(_io__raw_effect)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_effect))
            def handler(parent, _io__raw_effect=_io__raw_effect):
                self._raw_effect = _io__raw_effect.to_byte_array()
                if len(self._raw_effect) != self.len_effect:
                    raise kaitaistruct.ConsistencyError(u"raw(effect)", self.len_effect, len(self._raw_effect))
                parent.write_bytes(self._raw_effect)
            _io__raw_effect.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.effect._write__seq(_io__raw_effect)


        def _check(self):
            if self.effect._root != self._root:
                raise kaitaistruct.ConsistencyError(u"effect", self._root, self.effect._root)
            if self.effect._parent != self:
                raise kaitaistruct.ConsistencyError(u"effect", self, self.effect._parent)
            self._dirty = False


    class Notify(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H6020.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.word_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.BulkStatusFrameReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.StatusReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.LampReportsReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.AckReply(int(self.header), _io__raw_body, self, self._root)
                self.body._read()
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.query:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.report:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.Notify, self)._write__seq(io)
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
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.word_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, None, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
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


    class PackedSections(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PackedSections, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.segments = []
            i = 0
            while not self._io.is_eof():
                _t_segments = H6020.SegmentRecordReply(self._io, self, self._root)
                try:
                    _t_segments._read()
                finally:
                    self.segments.append(_t_segments)
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.segments)):
                pass
                self.segments[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H6020.PackedSections, self)._write__seq(io)
            for i in range(len(self.segments)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"segments", 0, self._io.size() - self._io.pos())
                self.segments[i]._write__seq(self._io)

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"segments", 0, self._io.size() - self._io.pos())


        def _check(self):
            for i in range(len(self.segments)):
                pass
                if self.segments[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"segments", self._root, self.segments[i]._root)
                if self.segments[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"segments", self, self.segments[i]._parent)

            self._dirty = False


    class PowerCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.PowerCmd, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class PowerReply(ReadWriteKaitaiStruct):
        """Only the first byte is power."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.PowerReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PresetColour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PresetColour, self).__init__(_io)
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
            super(H6020.PresetColour, self)._write__seq(io)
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
            super(H6020.PresetEdit, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.operation = KaitaiStream.resolve_enum(H6020.PresetOperation, self._io.read_u1())
            if not isinstance(self.operation, H6020.PresetOperation):
                raise kaitaistruct.ValidationNotInEnumError(self.operation, self._io, u"/types/preset_edit/seq/0")
            if self.operation == H6020.PresetOperation.reorder:
                pass
                self.num_entries = self._io.read_u1()

            self.entries = []
            for i in range((1 if self.operation == H6020.PresetOperation.add else self.num_entries)):
                _t_entries = H6020.PresetEntry(self._io, self, self._root)
                try:
                    _t_entries._read()
                finally:
                    self.entries.append(_t_entries)

            if  ((self.operation == H6020.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                self.scene = H6020.PresetSceneAdd(self._io, self, self._root)
                self.scene._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.operation == H6020.PresetOperation.reorder:
                pass

            for i in range(len(self.entries)):
                pass
                self.entries[i]._fetch_instances()

            if  ((self.operation == H6020.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                self.scene._fetch_instances()



        def _write__seq(self, io=None):
            super(H6020.PresetEdit, self)._write__seq(io)
            self._io.write_u1(int(self.operation))
            if self.operation == H6020.PresetOperation.reorder:
                pass
                self._io.write_u1(self.num_entries)

            for i in range(len(self.entries)):
                pass
                self.entries[i]._write__seq(self._io)

            if  ((self.operation == H6020.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                self.scene._write__seq(self._io)



        def _check(self):
            if not isinstance(self.operation, H6020.PresetOperation):
                raise kaitaistruct.ValidationNotInEnumError(self.operation, None, u"/types/preset_edit/seq/0")
            if self.operation == H6020.PresetOperation.reorder:
                pass

            if len(self.entries) != (1 if self.operation == H6020.PresetOperation.add else self.num_entries):
                raise kaitaistruct.ConsistencyError(u"entries", (1 if self.operation == H6020.PresetOperation.add else self.num_entries), len(self.entries))
            for i in range(len(self.entries)):
                pass
                if self.entries[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"entries", self._root, self.entries[i]._root)
                if self.entries[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"entries", self, self.entries[i]._parent)

            if  ((self.operation == H6020.PresetOperation.add) and (self.entries[0].kind == 1)) :
                pass
                if self.scene._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"scene", self._root, self.scene._root)
                if self.scene._parent != self:
                    raise kaitaistruct.ConsistencyError(u"scene", self, self.scene._parent)

            self._dirty = False


    class PresetEntry(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PresetEntry, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            if not self.kind <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.kind, self._io, u"/types/preset_entry/seq/0")
            self.value = self._io.read_bytes((2 if self.kind == 1 else 4))
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.PresetEntry, self)._write__seq(io)
            self._io.write_u1(self.kind)
            self._io.write_bytes(self.value)


        def _check(self):
            if not self.kind <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.kind, None, u"/types/preset_entry/seq/0")
            if len(self.value) != (2 if self.kind == 1 else 4):
                raise kaitaistruct.ConsistencyError(u"value", (2 if self.kind == 1 else 4), len(self.value))
            self._dirty = False


    class PresetQuery(ReadWriteKaitaiStruct):
        """Group 0 asks how many presets there are; group 1 asks for a page of them."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PresetQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.group = self._io.read_u1()
            if not self.group <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.group, self._io, u"/types/preset_query/seq/0")
            self.page = self._io.read_u1()
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.PresetQuery, self)._write__seq(io)
            self._io.write_u1(self.group)
            self._io.write_u1(self.page)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.group <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.group, None, u"/types/preset_query/seq/0")
            self._dirty = False


    class PresetRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PresetRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            _on = self.kind
            if _on == 0:
                pass
                self._raw_value = self._io.read_bytes(4)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = H6020.PresetColour(_io__raw_value, self, self._root)
                self.value._read()
            elif _on == 1:
                pass
                self._raw_value = self._io.read_bytes(4)
                _io__raw_value = KaitaiStream(BytesIO(self._raw_value))
                self.value = H6020.PresetScene(_io__raw_value, self, self._root)
                self.value._read()
            else:
                pass
                self.value = self._io.read_bytes(4)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.kind
            if _on == 0:
                pass
                self.value._fetch_instances()
            elif _on == 1:
                pass
                self.value._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.PresetRecord, self)._write__seq(io)
            self._io.write_u1(self.kind)
            _on = self.kind
            if _on == 0:
                pass
                _io__raw_value = KaitaiStream(BytesIO(bytearray(4)))
                self._io.add_child_stream(_io__raw_value)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (4))
                def handler(parent, _io__raw_value=_io__raw_value):
                    self._raw_value = _io__raw_value.to_byte_array()
                    if len(self._raw_value) != 4:
                        raise kaitaistruct.ConsistencyError(u"raw(value)", 4, len(self._raw_value))
                    parent.write_bytes(self._raw_value)
                _io__raw_value.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.value._write__seq(_io__raw_value)
            elif _on == 1:
                pass
                _io__raw_value = KaitaiStream(BytesIO(bytearray(4)))
                self._io.add_child_stream(_io__raw_value)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (4))
                def handler(parent, _io__raw_value=_io__raw_value):
                    self._raw_value = _io__raw_value.to_byte_array()
                    if len(self._raw_value) != 4:
                        raise kaitaistruct.ConsistencyError(u"raw(value)", 4, len(self._raw_value))
                    parent.write_bytes(self._raw_value)
                _io__raw_value.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.value._write__seq(_io__raw_value)
            else:
                pass
                self._io.write_bytes(self.value)


        def _check(self):
            _on = self.kind
            if _on == 0:
                pass
                if self.value._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"value", self._root, self.value._root)
                if self.value._parent != self:
                    raise kaitaistruct.ConsistencyError(u"value", self, self.value._parent)
            elif _on == 1:
                pass
                if self.value._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"value", self._root, self.value._root)
                if self.value._parent != self:
                    raise kaitaistruct.ConsistencyError(u"value", self, self.value._parent)
            else:
                pass
                if len(self.value) != 4:
                    raise kaitaistruct.ConsistencyError(u"value", 4, len(self.value))
            self._dirty = False


    class PresetReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PresetReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.group = self._io.read_u1()
            if self.group == 0:
                pass
                self.count = self._io.read_u1()

            if self.group != 0:
                pass
                self.page = self._io.read_u1()

            if self.group != 0:
                pass
                self.records = []
                for i in range(3):
                    _t_records = H6020.PresetRecord(self._io, self, self._root)
                    try:
                        _t_records._read()
                    finally:
                        self.records.append(_t_records)


            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.group == 0:
                pass

            if self.group != 0:
                pass

            if self.group != 0:
                pass
                for i in range(len(self.records)):
                    pass
                    self.records[i]._fetch_instances()




        def _write__seq(self, io=None):
            super(H6020.PresetReply, self)._write__seq(io)
            self._io.write_u1(self.group)
            if self.group == 0:
                pass
                self._io.write_u1(self.count)

            if self.group != 0:
                pass
                self._io.write_u1(self.page)

            if self.group != 0:
                pass
                for i in range(len(self.records)):
                    pass
                    self.records[i]._write__seq(self._io)


            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.group == 0:
                pass

            if self.group != 0:
                pass

            if self.group != 0:
                pass
                if len(self.records) != 3:
                    raise kaitaistruct.ConsistencyError(u"records", 3, len(self.records))
                for i in range(len(self.records)):
                    pass
                    if self.records[i]._root != self._root:
                        raise kaitaistruct.ConsistencyError(u"records", self._root, self.records[i]._root)
                    if self.records[i]._parent != self:
                        raise kaitaistruct.ConsistencyError(u"records", self, self.records[i]._parent)


            self._dirty = False


    class PresetScene(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PresetScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_code = self._io.read_u2le()
            self.music_code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.PresetScene, self)._write__seq(io)
            self._io.write_u2le(self.scene_code)
            self._io.write_u2le(self.music_code)


        def _check(self):
            self._dirty = False


    class PresetSceneAdd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.PresetSceneAdd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.music_code = self._io.read_u2le()
            self.subtype = self._io.read_u1()
            if not  ((self.subtype == 88) or (self.subtype == 255)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/preset_scene_add/seq/1")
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
            super(H6020.PresetSceneAdd, self)._write__seq(io)
            self._io.write_u2le(self.music_code)
            self._io.write_u1(self.subtype)
            if self.subtype != 255:
                pass
                self._io.write_u2le(self.len_data)

            if self.subtype != 255:
                pass
                self._io.write_bytes(self.data)



        def _check(self):
            if not  ((self.subtype == 88) or (self.subtype == 255)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, None, u"/types/preset_scene_add/seq/1")
            if self.subtype != 255:
                pass

            if self.subtype != 255:
                pass
                if len(self.data) != self.len_data:
                    raise kaitaistruct.ConsistencyError(u"data", self.len_data, len(self.data))

            self._dirty = False


    class RasterDrawing(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.RasterDrawing, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_effect = self._io.read_u2le()
            self._raw_effect = self._io.read_bytes(self.len_effect)
            _io__raw_effect = KaitaiStream(BytesIO(self._raw_effect))
            self.effect = H6020.GraffitiEffectPayload(_io__raw_effect, self, self._root)
            self.effect._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.effect._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.RasterDrawing, self)._write__seq(io)
            self._io.write_u2le(self.len_effect)
            _io__raw_effect = KaitaiStream(BytesIO(bytearray(self.len_effect)))
            self._io.add_child_stream(_io__raw_effect)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_effect))
            def handler(parent, _io__raw_effect=_io__raw_effect):
                self._raw_effect = _io__raw_effect.to_byte_array()
                if len(self._raw_effect) != self.len_effect:
                    raise kaitaistruct.ConsistencyError(u"raw(effect)", self.len_effect, len(self._raw_effect))
                parent.write_bytes(self._raw_effect)
            _io__raw_effect.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.effect._write__seq(_io__raw_effect)


        def _check(self):
            if self.effect._root != self._root:
                raise kaitaistruct.ConsistencyError(u"effect", self._root, self.effect._root)
            if self.effect._parent != self:
                raise kaitaistruct.ConsistencyError(u"effect", self, self.effect._parent)
            self._dirty = False


    class SceneEffectPayload(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.SceneEffectPayload, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            if not self.kind >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.kind, self._io, u"/types/scene_effect_payload/seq/0")
            if not self.kind <= 21:
                raise kaitaistruct.ValidationGreaterThanError(21, self.kind, self._io, u"/types/scene_effect_payload/seq/0")
            self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.SceneEffectPayload, self)._write__seq(io)
            self._io.write_u1(self.kind)
            self._io.write_bytes(self.body)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"body", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.kind >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.kind, None, u"/types/scene_effect_payload/seq/0")
            if not self.kind <= 21:
                raise kaitaistruct.ValidationGreaterThanError(21, self.kind, None, u"/types/scene_effect_payload/seq/0")
            self._dirty = False


    class SceneReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.SceneReply, self)._write__seq(io)
            self._io.write_u2le(self.scene_id)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SceneWithMusic(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.SceneWithMusic, self).__init__(_io)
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
            super(H6020.SceneWithMusic, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self._io.write_u2le(self.music_code)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SectionChunk(ReadWriteKaitaiStruct):
        """Concatenate the payloads in reply order before reading the section records."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.SectionChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u1()
            self.payload = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.SectionChunk, self)._write__seq(io)
            self._io.write_u1(self.index)
            self._io.write_bytes(self.payload)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"payload", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SegmentMask(ReadWriteKaitaiStruct):
        """Least-significant-bit-first selection of logical segments, little endian over every byte the body has left; a lamp with few segments leaves the high bytes zero.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.SegmentMask, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.bits = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.SegmentMask, self)._write__seq(io)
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
            super(H6020.SegmentPageReply, self).__init__(_io)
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
                _t_segments = H6020.SegmentRecordReply(self._io, self, self._root)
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
            super(H6020.SegmentPageReply, self)._write__seq(io)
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
            super(H6020.SegmentQueryBody, self).__init__(_io)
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
            super(H6020.SegmentQueryBody, self)._write__seq(io)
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
            super(H6020.SegmentRecordReply, self).__init__(_io)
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
            super(H6020.SegmentRecordReply, self)._write__seq(io)
            self._io.write_u1(self.brightness)
            self.colour._write__seq(self._io)


        def _check(self):
            self._dirty = False


    class SpeakerStatusReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.SpeakerStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.speaker = self._io.read_u1()
            self.connected = self._io.read_u1()
            self.pairing = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.SpeakerStatusReply, self)._write__seq(io)
            self._io.write_u1(self.speaker)
            self._io.write_u1(self.connected)
            self._io.write_u1(self.pairing)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def bluetooth_speaker(self):
            if hasattr(self, '_m_bluetooth_speaker'):
                return self._m_bluetooth_speaker

            self._m_bluetooth_speaker = self.speaker == 1
            return getattr(self, '_m_bluetooth_speaker', None)

        def _invalidate_bluetooth_speaker(self):
            del self._m_bluetooth_speaker
        @property
        def speaker_pairing(self):
            if hasattr(self, '_m_speaker_pairing'):
                return self._m_speaker_pairing

            self._m_speaker_pairing = self.pairing == 1
            return getattr(self, '_m_speaker_pairing', None)

        def _invalidate_speaker_pairing(self):
            del self._m_speaker_pairing

    class StaticBrightness(ReadWriteKaitaiStruct):
        """Segment-relative brightness, not the level of a white colour-temperature mode. It compounds with master brightness.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.StaticBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self._raw_mask = self._io.read_bytes_full()
            _io__raw_mask = KaitaiStream(BytesIO(self._raw_mask))
            self.mask = H6020.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.StaticBrightness, self)._write__seq(io)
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
            super(H6020.StaticCmd, self).__init__(_io)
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
                self.static_body = H6020.StaticBrightness(_io__raw_static_body, self, self._root)
                self.static_body._read()
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                self._raw_static_body = self._io.read_bytes(15)
                _io__raw_static_body = KaitaiStream(BytesIO(self._raw_static_body))
                self.static_body = H6020.StaticColour(_io__raw_static_body, self, self._root)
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
            super(H6020.StaticCmd, self)._write__seq(io)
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
            super(H6020.StaticColour, self).__init__(_io)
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
            self.mask = H6020.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.StaticColour, self)._write__seq(io)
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
            super(H6020.StaticReply, self).__init__(_io)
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
            super(H6020.StaticReply, self)._write__seq(io)
            self._io.write_u1(self.gradual)
            self._io.write_s2be(self.kelvin)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class StatusQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.gradual) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module) or (self.domain == standard_queries.StandardQueries.Domain.lamp_presets)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.ColourModeQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.lamp_presets:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.PresetQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.SegmentQueryBody(2, _io__raw_body, self, self._root)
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
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.gradual:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.lamp_presets:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.StatusQuery, self)._write__seq(io)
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
            elif _on == standard_queries.StandardQueries.Domain.lamp_presets:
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
                self._io.write_bytes(self.body)


        def _check(self):
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.gradual) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module) or (self.domain == standard_queries.StandardQueries.Domain.lamp_presets)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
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
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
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
            elif _on == standard_queries.StandardQueries.Domain.lamp_presets:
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
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.group_count != 2:
                    raise kaitaistruct.ConsistencyError(u"body", 2, self.body.group_count)
            else:
                pass
                if len(self.body) != 17:
                    raise kaitaistruct.ConsistencyError(u"body", 17, len(self.body))
            self._dirty = False


    class StatusReply(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H6020.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.gradual) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module) or (self.domain == standard_status.StandardStatus.Domain.lamp_presets)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.ColourModeBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.MusicGroupReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.lamp_presets:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.PresetReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.SegmentPageReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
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
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.lamp_presets:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.StatusReply, self)._write__seq(io)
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
            elif _on == standard_status.StandardStatus.Domain.lamp_presets:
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
            else:
                pass
                self._io.write_bytes(self.body)


        def _check(self):
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.gradual) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module) or (self.domain == standard_status.StandardStatus.Domain.lamp_presets)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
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
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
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
            elif _on == standard_status.StandardStatus.Domain.lamp_presets:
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
            else:
                pass
                if len(self.body) != 17:
                    raise kaitaistruct.ConsistencyError(u"body", 17, len(self.body))
            self._dirty = False


    class SwitchCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.SwitchCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_u1()
            if not  ((self.selector == 0) or (self.selector == 1) or (self.selector == 2) or (self.selector == 3) or (self.selector == 4) or (self.selector == 6) or (self.selector == 7) or (self.selector == 8) or (self.selector == 10) or (self.selector == 11)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, self._io, u"/types/switch_cmd/seq/0")
            self.value = self._io.read_u1()
            if not  ((self.value == 0) or (self.value == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.value, self._io, u"/types/switch_cmd/seq/1")
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/switch_cmd/seq/2")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6020.SwitchCmd, self)._write__seq(io)
            self._io.write_u1(self.selector)
            self._io.write_u1(self.value)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.selector == 0) or (self.selector == 1) or (self.selector == 2) or (self.selector == 3) or (self.selector == 4) or (self.selector == 6) or (self.selector == 7) or (self.selector == 8) or (self.selector == 10) or (self.selector == 11)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, None, u"/types/switch_cmd/seq/0")
            if not  ((self.value == 0) or (self.value == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.value, None, u"/types/switch_cmd/seq/1")
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/switch_cmd/seq/2")

            self._dirty = False


    class TouchKeyQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.TouchKeyQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = self._io.read_bytes(1)
            if not self.header == b"\xAC":
                raise kaitaistruct.ValidationNotEqualError(b"\xAC", self.header, self._io, u"/types/touch_key_query/seq/0")
            self.body = H6020.TouchKeyQueryBody(self._io, self, self._root)
            self.body._read()
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.TouchKeyQuery, self)._write__seq(io)
            self._io.write_bytes(self.header)
            self.body._write__seq(self._io)
            self._io.write_u1(self.checksum)


        def _check(self):
            if len(self.header) != 1:
                raise kaitaistruct.ConsistencyError(u"header", 1, len(self.header))
            if not self.header == b"\xAC":
                raise kaitaistruct.ValidationNotEqualError(b"\xAC", self.header, None, u"/types/touch_key_query/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class TouchKeyQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.TouchKeyQueryBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.command = self._io.read_bytes(2)
            if not self.command == b"\x03\x07":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x07", self.command, self._io, u"/types/touch_key_query_body/seq/0")
            self.domains = self._io.read_bytes(7)
            if not self.domains == b"\x42\x36\x7A\x71\x79\xA5\x41":
                raise kaitaistruct.ValidationNotEqualError(b"\x42\x36\x7A\x71\x79\xA5\x41", self.domains, self._io, u"/types/touch_key_query_body/seq/1")
            self.padding = self._io.read_bytes(9)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.TouchKeyQueryBody, self)._write__seq(io)
            self._io.write_bytes(self.command)
            self._io.write_bytes(self.domains)
            self._io.write_bytes(self.padding)


        def _check(self):
            if len(self.command) != 2:
                raise kaitaistruct.ConsistencyError(u"command", 2, len(self.command))
            if not self.command == b"\x03\x07":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x07", self.command, None, u"/types/touch_key_query_body/seq/0")
            if len(self.domains) != 7:
                raise kaitaistruct.ConsistencyError(u"domains", 7, len(self.domains))
            if not self.domains == b"\x42\x36\x7A\x71\x79\xA5\x41":
                raise kaitaistruct.ValidationNotEqualError(b"\x42\x36\x7A\x71\x79\xA5\x41", self.domains, None, u"/types/touch_key_query_body/seq/1")
            if len(self.padding) != 9:
                raise kaitaistruct.ConsistencyError(u"padding", 9, len(self.padding))
            self._dirty = False


    class TouchKeyReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.TouchKeyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.switches = self._io.read_u1()
            self.speaker_flags = self._io.read_u1()
            self.unknown = self._io.read_u1()
            if self._io.size() >= 4:
                pass
                self.flags = self._io.read_u1()

            self.tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self._io.size() >= 4:
                pass



        def _write__seq(self, io=None):
            super(H6020.TouchKeyReply, self)._write__seq(io)
            self._io.write_u1(self.switches)
            self._io.write_u1(self.speaker_flags)
            self._io.write_u1(self.unknown)
            if self._io.size() >= 4:
                pass
                self._io.write_u1(self.flags)

            self._io.write_bytes(self.tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def bluetooth_speaker(self):
            if hasattr(self, '_m_bluetooth_speaker'):
                return self._m_bluetooth_speaker

            self._m_bluetooth_speaker = self.speaker_flags & 128 != 0
            return getattr(self, '_m_bluetooth_speaker', None)

        def _invalidate_bluetooth_speaker(self):
            del self._m_bluetooth_speaker
        @property
        def energy_saving(self):
            if hasattr(self, '_m_energy_saving'):
                return self._m_energy_saving

            self._m_energy_saving = self.speaker_flags & 4 != 0
            return getattr(self, '_m_energy_saving', None)

        def _invalidate_energy_saving(self):
            del self._m_energy_saving
        @property
        def indicator_light(self):
            if hasattr(self, '_m_indicator_light'):
                return self._m_indicator_light

            self._m_indicator_light = self.speaker_flags & 2 != 0
            return getattr(self, '_m_indicator_light', None)

        def _invalidate_indicator_light(self):
            del self._m_indicator_light
        @property
        def is_on(self):
            """Either the lamp or the base is lit."""
            if hasattr(self, '_m_is_on'):
                return self._m_is_on

            self._m_is_on =  ((self.part_0) or (self.part_1)) 
            return getattr(self, '_m_is_on', None)

        def _invalidate_is_on(self):
            del self._m_is_on
        @property
        def pairing_effect(self):
            if hasattr(self, '_m_pairing_effect'):
                return self._m_pairing_effect

            self._m_pairing_effect = self.speaker_flags & 32 != 0
            return getattr(self, '_m_pairing_effect', None)

        def _invalidate_pairing_effect(self):
            del self._m_pairing_effect
        @property
        def pairing_sound(self):
            if hasattr(self, '_m_pairing_sound'):
                return self._m_pairing_sound

            self._m_pairing_sound = self.speaker_flags & 16 != 0
            return getattr(self, '_m_pairing_sound', None)

        def _invalidate_pairing_sound(self):
            del self._m_pairing_sound
        @property
        def part_0(self):
            if hasattr(self, '_m_part_0'):
                return self._m_part_0

            self._m_part_0 = self.switches & 64 != 0
            return getattr(self, '_m_part_0', None)

        def _invalidate_part_0(self):
            del self._m_part_0
        @property
        def part_1(self):
            if hasattr(self, '_m_part_1'):
                return self._m_part_1

            self._m_part_1 = self.switches & 32 != 0
            return getattr(self, '_m_part_1', None)

        def _invalidate_part_1(self):
            del self._m_part_1
        @property
        def speaker_pairing(self):
            if hasattr(self, '_m_speaker_pairing'):
                return self._m_speaker_pairing

            self._m_speaker_pairing = self.speaker_flags & 64 != 0
            return getattr(self, '_m_speaker_pairing', None)

        def _invalidate_speaker_pairing(self):
            del self._m_speaker_pairing
        @property
        def touch_key(self):
            if hasattr(self, '_m_touch_key'):
                return self._m_touch_key

            if self._io.size() >= 4:
                pass
                self._m_touch_key = self.flags & 128 != 0

            return getattr(self, '_m_touch_key', None)

        def _invalidate_touch_key(self):
            del self._m_touch_key
        @property
        def touch_wake(self):
            if hasattr(self, '_m_touch_wake'):
                return self._m_touch_wake

            if self._io.size() >= 4:
                pass
                self._m_touch_wake = self.flags & 64 != 0

            return getattr(self, '_m_touch_wake', None)

        def _invalidate_touch_wake(self):
            del self._m_touch_wake

    class UploadBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.lamp_presets) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.lamp_presets:
                pass
                self.body = H6020.PresetEdit(self._io, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self.body = H6020.MusicBody(self._io, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                pass
                self.body = H6020.NativeEffect(self._io, self, self._root)
                self.body._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/upload_body/seq/3")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.lamp_presets:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                pass
                self.body._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6020.UploadBody, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_u1(int(self.subtype))
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.lamp_presets:
                pass
                self.body._write__seq(self._io)
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self.body._write__seq(self._io)
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                pass
                self.body._write__seq(self._io)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.lamp_presets) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, None, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.lamp_presets:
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/upload_body/seq/3")

            self._dirty = False


    class VersionTripletReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.VersionTripletReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.major = self._io.read_s1()
            self.minor = self._io.read_s1()
            self.patch = self._io.read_s1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6020.VersionTripletReply, self)._write__seq(io)
            self._io.write_s1(self.major)
            self._io.write_s1(self.minor)
            self._io.write_s1(self.patch)


        def _check(self):
            self._dirty = False


    class WifiInfoReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.WifiInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mac = self._io.read_bytes(6)
            self.firmware = H6020.VersionTripletReply(self._io, self, self._root)
            self.firmware._read()
            self.hardware = H6020.VersionTripletReply(self._io, self, self._root)
            self.hardware._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.firmware._fetch_instances()
            self.hardware._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.WifiInfoReply, self)._write__seq(io)
            self._io.write_bytes(self.mac)
            self.firmware._write__seq(self._io)
            self.hardware._write__seq(self._io)


        def _check(self):
            if len(self.mac) != 6:
                raise kaitaistruct.ConsistencyError(u"mac", 6, len(self.mac))
            if self.firmware._root != self._root:
                raise kaitaistruct.ConsistencyError(u"firmware", self._root, self.firmware._root)
            if self.firmware._parent != self:
                raise kaitaistruct.ConsistencyError(u"firmware", self, self.firmware._parent)
            if self.hardware._root != self._root:
                raise kaitaistruct.ConsistencyError(u"hardware", self._root, self.hardware._root)
            if self.hardware._parent != self:
                raise kaitaistruct.ConsistencyError(u"hardware", self, self.hardware._parent)
            self._dirty = False


    class WordIndexedUploadBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.WordIndexedUploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload16.Upload16.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                raise kaitaistruct.ValidationNotEqualError(effect_bodies.EffectBodies.UploadSubtype.native_layers, self.subtype, self._io, u"/types/word_indexed_upload_body/seq/1")
            self.drawing = H6020.RasterDrawing(self._io, self, self._root)
            self.drawing._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            self.drawing._fetch_instances()


        def _write__seq(self, io=None):
            super(H6020.WordIndexedUploadBody, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_u1(int(self.subtype))
            self.drawing._write__seq(self._io)


        def _check(self):
            if not self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                raise kaitaistruct.ValidationNotEqualError(effect_bodies.EffectBodies.UploadSubtype.native_layers, self.subtype, None, u"/types/word_indexed_upload_body/seq/1")
            if self.drawing._root != self._root:
                raise kaitaistruct.ConsistencyError(u"drawing", self._root, self.drawing._root)
            if self.drawing._parent != self:
                raise kaitaistruct.ConsistencyError(u"drawing", self, self.drawing._parent)
            self._dirty = False


    class Write(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.Write, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.word_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/write/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(self._io.size() - 2)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.TouchKeyQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.byte_index_upload:
                pass
                self._raw_body = self._io.read_bytes(self._io.size() - 2)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = upload.Upload.FrameBody(_io__raw_body)
                self.body._read()
            elif _on == framing.Framing.Prefix.command:
                pass
                self._raw_body = self._io.read_bytes(self._io.size() - 2)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(self._io.size() - 2)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6020.StatusQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.word_index_upload:
                pass
                self._raw_body = self._io.read_bytes(self._io.size() - 2)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = upload16.Upload16.FrameBody(_io__raw_body)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(self._io.size() - 2)
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.byte_index_upload:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.command:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.query:
                pass
                self.body._fetch_instances()
            elif _on == framing.Framing.Prefix.word_index_upload:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6020.Write, self)._write__seq(io)
            self._io.write_u1(int(self.header))
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self._io.size() - 2)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - 2))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self._io.size() - 2:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self._io.size() - 2, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == framing.Framing.Prefix.byte_index_upload:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self._io.size() - 2)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - 2))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self._io.size() - 2:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self._io.size() - 2, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == framing.Framing.Prefix.command:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self._io.size() - 2)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - 2))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self._io.size() - 2:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self._io.size() - 2, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == framing.Framing.Prefix.query:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self._io.size() - 2)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - 2))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self._io.size() - 2:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self._io.size() - 2, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            elif _on == framing.Framing.Prefix.word_index_upload:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self._io.size() - 2)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._io.size() - 2))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self._io.size() - 2:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self._io.size() - 2, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            else:
                pass
                if len(self.body) != self._io.size() - 2:
                    raise kaitaistruct.ConsistencyError(u"body", self._io.size() - 2, len(self.body))
                self._io.write_bytes(self.body)
            self._io.write_u1(self.checksum)


        def _check(self):
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.word_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, None, u"/types/write/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == framing.Framing.Prefix.byte_index_upload:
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
            elif _on == framing.Framing.Prefix.word_index_upload:
                pass
            else:
                pass
            self._dirty = False


    class ZeroBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6020.ZeroBody, self).__init__(_io)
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
            super(H6020.ZeroBody, self)._write__seq(io)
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




H6020.GraffitiEffectPayload.kind = b'\x16'
H6020.TouchKeyQuery.header = b'\xac'
H6020.TouchKeyQueryBody.command = b'\x03\x07'
H6020.TouchKeyQueryBody.domains = b'B6zqy\xa5A'
H6020.TouchKeyQueryBody.padding = bytes(9)
H6020.FirstFrameReply.command = b'\x03'
H6020.FirstFrameReply.discriminator = b'\x00'
H6020.MatrixMotion.fixed_reserved = b'\x00\x00'
H6020.MatrixMotion.fixed_ball_setting = b'\x03'
H6020.MatrixMotion.fixed_ripple_settings = b'\x01\x01'
H6020.MatrixMotion.fixed_mode = b'\x00'
H6020.MatrixMotion.fixed_kaleidoscope_mode = b'\x01'

H6020.MusicMode.body = H6020.MusicBody
H6020.MusicBody.layouts = {
    H6020.MusicMode.rhythm: (H6020.MusicStyle, {'style': int}, 1),
    H6020.MusicMode.beat_a: (H6020.MusicStyle, {'style': int}, 1),
    H6020.MusicMode.beat_b: (H6020.MusicStyle, {'style': int}, 1),
    H6020.MusicMode.separation: (H6020.MusicSeparation, {'gradient': int, 'direction': H6020.MusicSpread, 'reserved': int, 'speed': int}, 4),
    H6020.MusicMode.hopping: (H6020.MusicBackground, {'base_colour': tuple, 'relative_brightness': int}, 1 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.bloom: (H6020.MusicBackground, {'base_colour': tuple, 'relative_brightness': int}, 1 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.gridding: (H6020.MusicBackground, {'base_colour': tuple, 'relative_brightness': int}, 1 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.ripple: (H6020.MusicBackground, {'base_colour': tuple, 'relative_brightness': int}, 1 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.meteor_shower: (H6020.MusicBackground, {'base_colour': tuple, 'relative_brightness': int}, 1 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.drifting: (H6020.MusicBackground, {'base_colour': tuple, 'relative_brightness': int}, 1 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.sky: (H6020.MusicSky, {'base_colour': tuple}, 0 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.color_painting: (H6020.MusicPainting, {'reserved': int, 'base_colour': tuple, 'relative_brightness': int}, 2 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.dandelion: (H6020.MusicDandelion, {'direction': H6020.MusicVertical, 'colourful_effect': int, 'base_colour': tuple, 'relative_brightness': int}, 3 + 1 * shared_values.SharedValues().rgb_size),
    H6020.MusicMode.windmill: (H6020.MusicWindmill, {'direction': H6020.MusicRotation}, 1),
}
