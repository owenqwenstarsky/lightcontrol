# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import bulk_status
from . import dreamview_module
from . import effect_bodies
from . import framing
from . import lamp_reports
from . import power_on
from . import shared_values
from . import standard_commands
from . import standard_queries
from . import standard_status
from . import upload
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H1771(ReadWriteKaitaiStruct):
    """A table lamp that lights the room and washes the wall behind it with colour."""

    class BacklightMode(IntEnum):
        rhythm = 4
        piano = 52
        pulse = 72
        rolling = 73
        flowing = 81
        expansion = 174

    class BacklightStyle(IntEnum):
        soft = 0
        dynamic = 1

    class CommandOp(IntEnum):
        power = 1
        brightness = 4
        multi = 5
        indexed_enable = 54
        power_on_behaviour = 65
        dreamview_module = 96
        gradual = 163

    class ReadMode(IntEnum):
        scene = 4
        diy = 10
        static = 13
        music = 19
        observed_static = 21
    def __init__(self, _io=None, _parent=None, _root=None):
        super(H1771, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(H1771, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class AckReply(ReadWriteKaitaiStruct):
        def __init__(self, protocol, _io=None, _parent=None, _root=None):
            super(H1771.AckReply, self).__init__(_io)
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
            super(H1771.AckReply, self)._write__seq(io)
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
            super(H1771.AppliedArea, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.width_tenths = self._io.read_bits_int_be(4)
            self.start_tenths = self._io.read_bits_int_be(4)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.AppliedArea, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.width_tenths)
            self._io.write_bits_int_be(4, self.start_tenths)


        def _check(self):
            self._dirty = False


    class Backlight(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Backlight, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H1771.BacklightMode, self._io.read_u1())
            if not isinstance(self.mode, H1771.BacklightMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/backlight/seq/0")
            self.num_palette = self._io.read_u1()
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            _on = self.mode
            if _on == H1771.BacklightMode.expansion:
                pass
                self.tail = H1771.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H1771.BacklightMode.flowing:
                pass
                self.tail = H1771.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H1771.BacklightMode.piano:
                pass
                self.tail = H1771.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H1771.BacklightMode.pulse:
                pass
                self.tail = H1771.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H1771.BacklightMode.rhythm:
                pass
                self.tail = H1771.BacklightRhythm(self._io, self, self._root)
                self.tail._read()
            elif _on == H1771.BacklightMode.rolling:
                pass
                self.tail = H1771.Empty(self._io, self, self._root)
                self.tail._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/backlight/seq/4")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            _on = self.mode
            if _on == H1771.BacklightMode.expansion:
                pass
                self.tail._fetch_instances()
            elif _on == H1771.BacklightMode.flowing:
                pass
                self.tail._fetch_instances()
            elif _on == H1771.BacklightMode.piano:
                pass
                self.tail._fetch_instances()
            elif _on == H1771.BacklightMode.pulse:
                pass
                self.tail._fetch_instances()
            elif _on == H1771.BacklightMode.rhythm:
                pass
                self.tail._fetch_instances()
            elif _on == H1771.BacklightMode.rolling:
                pass
                self.tail._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H1771.Backlight, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            _on = self.mode
            if _on == H1771.BacklightMode.expansion:
                pass
                self.tail._write__seq(self._io)
            elif _on == H1771.BacklightMode.flowing:
                pass
                self.tail._write__seq(self._io)
            elif _on == H1771.BacklightMode.piano:
                pass
                self.tail._write__seq(self._io)
            elif _on == H1771.BacklightMode.pulse:
                pass
                self.tail._write__seq(self._io)
            elif _on == H1771.BacklightMode.rhythm:
                pass
                self.tail._write__seq(self._io)
            elif _on == H1771.BacklightMode.rolling:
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
            if not isinstance(self.mode, H1771.BacklightMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/backlight/seq/0")
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            _on = self.mode
            if _on == H1771.BacklightMode.expansion:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H1771.BacklightMode.flowing:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H1771.BacklightMode.piano:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H1771.BacklightMode.pulse:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H1771.BacklightMode.rhythm:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H1771.BacklightMode.rolling:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/backlight/seq/4")

            self._dirty = False


    class BacklightRhythm(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.BacklightRhythm, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.style = KaitaiStream.resolve_enum(H1771.BacklightStyle, self._io.read_u1())
            if not isinstance(self.style, H1771.BacklightStyle):
                raise kaitaistruct.ValidationNotInEnumError(self.style, self._io, u"/types/backlight_rhythm/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.BacklightRhythm, self)._write__seq(io)
            self._io.write_u1(int(self.style))


        def _check(self):
            if not isinstance(self.style, H1771.BacklightStyle):
                raise kaitaistruct.ValidationNotInEnumError(self.style, None, u"/types/backlight_rhythm/seq/0")
            self._dirty = False


    class BrightnessBlock(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.BrightnessBlock, self).__init__(_io)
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
            super(H1771.BrightnessBlock, self)._write__seq(io)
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
            super(H1771.BrightnessCmd, self).__init__(_io)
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
            super(H1771.BrightnessCmd, self)._write__seq(io)
            self._io.write_u1(self.percent)


        def _check(self):
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, None, u"/types/brightness_cmd/seq/0")
            self._dirty = False


    class BrightnessReply(ReadWriteKaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.BrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class BulkPayload(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H1771.BulkPayload, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.records = []
            i = 0
            while not self._io.is_eof():
                _t_records = H1771.Record(self.segment_count, self.group_size, self._io, self, self._root)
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
            super(H1771.BulkPayload, self)._write__seq(io)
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
                if self.records[i].segment_count != self.segment_count:
                    raise kaitaistruct.ConsistencyError(u"records", self.segment_count, self.records[i].segment_count)
                if self.records[i].group_size != self.group_size:
                    raise kaitaistruct.ConsistencyError(u"records", self.group_size, self.records[i].group_size)

            self._dirty = False


    class BulkStatusBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.BulkStatusBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.BulkStatusBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class BulkStatusFlagReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.BulkStatusFlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.BulkStatusFlagReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class BulkStatusFrameReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.BulkStatusFrameReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u1()
            _on = self.index
            if _on == 0:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.FirstFrameReply(_io__raw_body, self, self._root)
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
            super(H1771.BulkStatusFrameReply, self)._write__seq(io)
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


    class BulkStatusPowerReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.BulkStatusPowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.BulkStatusPowerReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class ColourMode(ReadWriteKaitaiStruct):
        def __init__(self, combined, _io=None, _parent=None, _root=None):
            super(H1771.ColourMode, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.combined = combined

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(H1771.ReadMode, self._io.read_u1())
            if not isinstance(self.selector, H1771.ReadMode):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, self._io, u"/types/colour_mode/seq/0")
            _on = self.selector
            if _on == H1771.ReadMode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H1771.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H1771.ReadMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.ShortMusicReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == H1771.ReadMode.observed_static:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H1771.StaticMode(False, _io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H1771.ReadMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H1771.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H1771.ReadMode.static:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H1771.StaticMode((not (self.combined)), _io__raw_mode_body, self, self._root)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.selector
            if _on == H1771.ReadMode.diy:
                pass
                self.mode_body._fetch_instances()
            elif _on == H1771.ReadMode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == H1771.ReadMode.observed_static:
                pass
                self.mode_body._fetch_instances()
            elif _on == H1771.ReadMode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == H1771.ReadMode.static:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H1771.ColourMode, self)._write__seq(io)
            self._io.write_u1(int(self.selector))
            _on = self.selector
            if _on == H1771.ReadMode.diy:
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
            elif _on == H1771.ReadMode.music:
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
            elif _on == H1771.ReadMode.observed_static:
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
            elif _on == H1771.ReadMode.scene:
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
            elif _on == H1771.ReadMode.static:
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
            if not isinstance(self.selector, H1771.ReadMode):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, None, u"/types/colour_mode/seq/0")
            _on = self.selector
            if _on == H1771.ReadMode.diy:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H1771.ReadMode.music:
                pass
            elif _on == H1771.ReadMode.observed_static:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
                if self.mode_body.has_temperature != False:
                    raise kaitaistruct.ConsistencyError(u"mode_body", False, self.mode_body.has_temperature)
            elif _on == H1771.ReadMode.scene:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H1771.ReadMode.static:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
                if self.mode_body.has_temperature != (not (self.combined)):
                    raise kaitaistruct.ConsistencyError(u"mode_body", (not (self.combined)), self.mode_body.has_temperature)
            else:
                pass
            self._dirty = False

        @property
        def mode(self):
            if hasattr(self, '_m_mode'):
                return self._m_mode

            self._m_mode = (H1771.ReadMode.static if self.selector == H1771.ReadMode.observed_static else self.selector)
            return getattr(self, '_m_mode', None)

        def _invalidate_mode(self):
            del self._m_mode

    class CommandWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(H1771.CommandOp, self._io.read_u1())
            if not isinstance(self.opcode, H1771.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H1771.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.BrightnessCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H1771.CommandOp.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupCommand(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H1771.CommandOp.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.FlagCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H1771.CommandOp.indexed_enable:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.Enable(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H1771.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H1771.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.PowerCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H1771.CommandOp.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.Setting(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            _ = self.body
            if not  ((self.opcode != H1771.CommandOp.indexed_enable) or (_.part <= 1)) :
                raise kaitaistruct.ValidationExprError(self.body, self._io, u"/types/command_write/seq/1")
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.opcode
            if _on == H1771.CommandOp.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H1771.CommandOp.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == H1771.CommandOp.gradual:
                pass
                self.body._fetch_instances()
            elif _on == H1771.CommandOp.indexed_enable:
                pass
                self.body._fetch_instances()
            elif _on == H1771.CommandOp.multi:
                pass
                self.body._fetch_instances()
            elif _on == H1771.CommandOp.power:
                pass
                self.body._fetch_instances()
            elif _on == H1771.CommandOp.power_on_behaviour:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H1771.CommandWrite, self)._write__seq(io)
            self._io.write_u1(int(self.opcode))
            _on = self.opcode
            if _on == H1771.CommandOp.brightness:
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
            elif _on == H1771.CommandOp.dreamview_module:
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
            elif _on == H1771.CommandOp.gradual:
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
            elif _on == H1771.CommandOp.indexed_enable:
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
            elif _on == H1771.CommandOp.multi:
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
            elif _on == H1771.CommandOp.power:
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
            elif _on == H1771.CommandOp.power_on_behaviour:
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
            if not isinstance(self.opcode, H1771.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, None, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H1771.CommandOp.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H1771.CommandOp.dreamview_module:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H1771.CommandOp.gradual:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H1771.CommandOp.indexed_enable:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H1771.CommandOp.multi:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H1771.CommandOp.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H1771.CommandOp.power_on_behaviour:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
                if len(self.body) != 17:
                    raise kaitaistruct.ConsistencyError(u"body", 17, len(self.body))
            _ = self.body
            if not  ((self.opcode != H1771.CommandOp.indexed_enable) or (_.part <= 1)) :
                raise kaitaistruct.ValidationExprError(self.body, None, u"/types/command_write/seq/1")
            self._dirty = False


    class CustomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.CustomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.piece_ics = self._io.read_u1()
            self.gap_ics = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.CustomSelection, self)._write__seq(io)
            self._io.write_u1(self.piece_ics)
            self._io.write_u1(self.gap_ics)


        def _check(self):
            self._dirty = False


    class DetailReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.DetailReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(lamp_reports.LampReports.DetailKind, self._io.read_u1())
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.SwitchesReply(_io__raw_body, self, self._root)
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
            super(H1771.DetailReply, self)._write__seq(io)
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


    class Distribution(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Distribution, self).__init__(_io)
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
            super(H1771.Distribution, self)._write__seq(io)
            self._io.write_bits_int_be(1, int(self.backwards))
            self._io.write_bits_int_be(3, self.unknown_extensions)
            self._io.write_bits_int_be(4, self.method)


        def _check(self):
            self._dirty = False


    class DiyReply(ReadWriteKaitaiStruct):
        """The reference reads a signed number. Keep its unsigned wire identity for comparison with outgoing selectors."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.DiyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.signed_code = self._io.read_s2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.DiyReply, self)._write__seq(io)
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

    class DualSectionBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.DualSectionBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u2le()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H1771.Sections(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.DualSectionBody, self)._write__seq(io)
            self._io.write_u2le(self.len_body)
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

            self._m_encoded_size = 2 + self.len_body
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size

    class EffectLayer(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.EffectLayer, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.applied_area = H1771.AppliedArea(self._io, self, self._root)
            self.applied_area._read()
            self.selection = H1771.LayerSelection(self._io, self, self._root)
            self.selection._read()
            self.layer_flags = H1771.LayerFlags(self._io, self, self._root)
            self.layer_flags._read()
            self.num_brightness_blocks = self._io.read_u1()
            self.brightness_blocks = []
            for i in range(self.num_brightness_blocks):
                _t_brightness_blocks = H1771.BrightnessBlock(self._io, self, self._root)
                try:
                    _t_brightness_blocks._read()
                finally:
                    self.brightness_blocks.append(_t_brightness_blocks)

            self.distribution = H1771.Distribution(self._io, self, self._root)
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

            self.selected_area_movement = H1771.Movement(self._io, self, self._root)
            self.selected_area_movement._read()
            self.overall_movement = H1771.Movement(self._io, self, self._root)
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
            super(H1771.EffectLayer, self)._write__seq(io)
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
            super(H1771.Empty, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            pass
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.Empty, self)._write__seq(io)


        def _check(self):
            self._dirty = False


    class Enable(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Enable, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.part = self._io.read_u1()
            self.enabled = self._io.read_u1()
            if not  ((self.enabled == 0) or (self.enabled == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.enabled, self._io, u"/types/enable/seq/1")
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.Enable, self)._write__seq(io)
            self._io.write_u1(self.part)
            self._io.write_u1(self.enabled)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.enabled == 0) or (self.enabled == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.enabled, None, u"/types/enable/seq/1")
            self._dirty = False


    class FirstFrameReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.FirstFrameReply, self).__init__(_io)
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
            super(H1771.FirstFrameReply, self)._write__seq(io)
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
            super(H1771.FlagCmd, self).__init__(_io)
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
            super(H1771.FlagCmd, self)._write__seq(io)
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
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.FlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.FlagReply, self)._write__seq(io)
            self._io.write_u1(self.value)


        def _check(self):
            self._dirty = False

        @property
        def enabled(self):
            if hasattr(self, '_m_enabled'):
                return self._m_enabled

            self._m_enabled = self.value == 1
            return getattr(self, '_m_enabled', None)

        def _invalidate_enabled(self):
            del self._m_enabled

    class FlagsReply(ReadWriteKaitaiStruct):
        def __init__(self, num_parts, _io=None, _parent=None, _root=None):
            super(H1771.FlagsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.num_parts = num_parts

        def _read(self):
            self.parts = []
            for i in range(self.num_parts):
                _t_parts = H1771.FlagReply(self._io, self, self._root)
                try:
                    _t_parts._read()
                finally:
                    self.parts.append(_t_parts)

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.parts)):
                pass
                self.parts[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H1771.FlagsReply, self)._write__seq(io)
            for i in range(len(self.parts)):
                pass
                self.parts[i]._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.parts) != self.num_parts:
                raise kaitaistruct.ConsistencyError(u"parts", self.num_parts, len(self.parts))
            for i in range(len(self.parts)):
                pass
                if self.parts[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"parts", self._root, self.parts[i]._root)
                if self.parts[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"parts", self, self.parts[i]._parent)

            self._dirty = False


    class HardwareQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.HardwareQueryBody, self).__init__(_io)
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
            super(H1771.HardwareQueryBody, self)._write__seq(io)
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


    class LampReportsBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.LampReportsBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.LampReportsBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class LayerFlags(ReadWriteKaitaiStruct):
        """Brightness algorithm 0..2 and brightness type 0..3; other values are preserved."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.LayerFlags, self).__init__(_io)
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
            super(H1771.LayerFlags, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.brightness_algorithm)
            self._io.write_bits_int_be(2, self.unknown_type_high)
            self._io.write_bits_int_be(1, int(self.brightness_gradient))
            self._io.write_bits_int_be(1, int(self.unknown_type_low))


        def _check(self):
            self._dirty = False


    class LayerRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.LayerRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H1771.EffectLayer(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.LayerRecord, self)._write__seq(io)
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
            super(H1771.LayerSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.select_type = KaitaiStream.resolve_enum(shared_values.SharedValues.SelectType, self._io.read_u1())
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                self.parameters = H1771.CustomSelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                self.parameters = H1771.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                self.parameters = H1771.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                self.parameters = H1771.RandomSelection(self._io, self, self._root)
                self.parameters._read()
            else:
                pass
                self.parameters = H1771.UnknownSelection(self._io, self, self._root)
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
            super(H1771.LayerSelection, self)._write__seq(io)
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
            super(H1771.LayeredEffect, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = H1771.LayerRecord(self._io, self, self._root)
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
            super(H1771.LayeredEffect, self)._write__seq(io)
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

    class ModeQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.ModeQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(1)
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, self._io, u"/types/mode_query/seq/0")
            self.padding = H1771.ZeroBody(self._io, self, self._root)
            self.padding._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.ModeQuery, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            self.padding._write__seq(self._io)


        def _check(self):
            if len(self.selector) != 1:
                raise kaitaistruct.ConsistencyError(u"selector", 1, len(self.selector))
            if not self.selector == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.selector, None, u"/types/mode_query/seq/0")
            if self.padding._root != self._root:
                raise kaitaistruct.ConsistencyError(u"padding", self._root, self.padding._root)
            if self.padding._parent != self:
                raise kaitaistruct.ConsistencyError(u"padding", self, self.padding._parent)
            self._dirty = False


    class Movement(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Movement, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.flags = H1771.MovementFlags(self._io, self, self._root)
            self.flags._read()
            self.interval = self._io.read_u1()
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.flags._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.Movement, self)._write__seq(io)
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
            super(H1771.MovementFlags, self).__init__(_io)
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
            super(H1771.MovementFlags, self)._write__seq(io)
            self._io.write_bits_int_be(3, self.unknown_high)
            self._io.write_bits_int_be(1, int(self.enabled))
            self._io.write_bits_int_be(1, int(self.unknown_middle))
            self._io.write_bits_int_be(1, int(self.enter_exit_effect))
            self._io.write_bits_int_be(2, self.direction)


        def _check(self):
            self._dirty = False


    class Multi(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(standard_commands.StandardCommands.MultiSub, self._io.read_u1())
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.static)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H1771.SavedDiy(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H1771.MusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H1771.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H1771.StaticCmd(_io__raw_sub_body, self, self._root)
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
            super(H1771.Multi, self)._write__seq(io)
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
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.music) or (self.sub == standard_commands.StandardCommands.MultiSub.static)) :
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


    class MusicGroupCommand(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.MusicGroupCommand, self).__init__(_io)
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
                self.body = H1771.MusicGroupLevel(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupConnection(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupFlag(_io__raw_body, self, self._root)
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
            super(H1771.MusicGroupCommand, self)._write__seq(io)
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
            super(H1771.MusicGroupConnection, self).__init__(_io)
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
            super(H1771.MusicGroupConnection, self)._write__seq(io)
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
            super(H1771.MusicGroupConnections, self).__init__(_io)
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
            super(H1771.MusicGroupConnections, self)._write__seq(io)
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
            super(H1771.MusicGroupFlag, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.MusicGroupFlag, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MusicGroupLevel(ReadWriteKaitaiStruct):
        """Sets one position's brightness; position 0 is the lamp itself, or the whole group with one brightness."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.MusicGroupLevel, self).__init__(_io)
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
            super(H1771.MusicGroupLevel, self)._write__seq(io)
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
            super(H1771.MusicGroupLevels, self).__init__(_io)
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
            super(H1771.MusicGroupLevels, self)._write__seq(io)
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
            super(H1771.MusicGroupQuery, self).__init__(_io)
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
            super(H1771.MusicGroupQuery, self)._write__seq(io)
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
            super(H1771.MusicGroupReply, self).__init__(_io)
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
                self.body = H1771.MusicGroupLevels(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupConnections(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupFlag(_io__raw_body, self, self._root)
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
            super(H1771.MusicGroupReply, self)._write__seq(io)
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
            super(H1771.MusicGroupReport, self).__init__(_io)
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
            super(H1771.MusicGroupReport, self)._write__seq(io)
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


    class MusicSelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H1771.BacklightMode, self._io.read_u1())
            if not isinstance(self.mode, H1771.BacklightMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/music_selector/seq/0")
            self.sensitivity = self._io.read_u1()
            self.padding = H1771.ZeroBody(self._io, self, self._root)
            self.padding._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.MusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.sensitivity)
            self.padding._write__seq(self._io)


        def _check(self):
            if not isinstance(self.mode, H1771.BacklightMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/music_selector/seq/0")
            if self.padding._root != self._root:
                raise kaitaistruct.ConsistencyError(u"padding", self._root, self.padding._root)
            if self.padding._parent != self:
                raise kaitaistruct.ConsistencyError(u"padding", self, self.padding._parent)
            self._dirty = False


    class NativeBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.NativeBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.effect = H1771.DualSectionBody(self._io, self, self._root)
            self.effect._read()
            self.padding = H1771.ZeroBody(self._io, self, self._root)
            self.padding._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.effect._fetch_instances()
            self.padding._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.NativeBody, self)._write__seq(io)
            self.effect._write__seq(self._io)
            self.padding._write__seq(self._io)


        def _check(self):
            if self.effect._root != self._root:
                raise kaitaistruct.ConsistencyError(u"effect", self._root, self.effect._root)
            if self.effect._parent != self:
                raise kaitaistruct.ConsistencyError(u"effect", self, self.effect._parent)
            if self.padding._root != self._root:
                raise kaitaistruct.ConsistencyError(u"padding", self._root, self.padding._root)
            if self.padding._parent != self:
                raise kaitaistruct.ConsistencyError(u"padding", self, self.padding._parent)
            self._dirty = False


    class Notify(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H1771.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.bulk) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.report)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.BulkStatusFrameReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.byte_index_upload:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.UploadAck(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.StatusReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.Report(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.AckReply(int(self.header), _io__raw_body, self, self._root)
                self.body._read()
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
            super(H1771.Notify, self)._write__seq(io)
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
            elif _on == framing.Framing.Prefix.byte_index_upload:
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
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.bulk) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.report)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, None, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == framing.Framing.Prefix.byte_index_upload:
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


    class PayloadVersionReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.PayloadVersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.version_bytes = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.PayloadVersionReply, self)._write__seq(io)
            self._io.write_bytes(self.version_bytes)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"version_bytes", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PowerCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.PowerCmd, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class PowerOnReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.PowerOnReply, self).__init__(_io)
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
            super(H1771.PowerOnReply, self)._write__seq(io)
            self._io.write_u1(self.unknown_prefix)
            self._io.write_u1(int(self.state))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PowerReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.PowerReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def is_on(self):
            if hasattr(self, '_m_is_on'):
                return self._m_is_on

            self._m_is_on = self.value == 1
            return getattr(self, '_m_is_on', None)

        def _invalidate_is_on(self):
            del self._m_is_on

    class QuantitySelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.QuantitySelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.quantity = self._io.read_u2be()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.QuantitySelection, self)._write__seq(io)
            self._io.write_u2be(self.quantity)


        def _check(self):
            self._dirty = False


    class QueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.QueryBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.command = self._io.read_bytes(1)
            if not self.command == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.command, self._io, u"/types/query_body/seq/0")
            self.num_domains = self._io.read_u1()
            if not self.num_domains <= self.capacity:
                raise kaitaistruct.ValidationGreaterThanError(self.capacity, self.num_domains, self._io, u"/types/query_body/seq/1")
            self.domains = []
            for i in range(self.num_domains):
                self.domains.append(KaitaiStream.resolve_enum(bulk_status.BulkStatus.Domain, self._io.read_u1()))
                if not isinstance(self.domains[i], bulk_status.BulkStatus.Domain):
                    raise kaitaistruct.ValidationNotInEnumError(self.domains[i], self._io, u"/types/query_body/seq/2")

            self.padding = self._io.read_bytes(self.capacity - self.num_domains)
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.domains)):
                pass



        def _write__seq(self, io=None):
            super(H1771.QueryBody, self)._write__seq(io)
            self._io.write_bytes(self.command)
            self._io.write_u1(self.num_domains)
            for i in range(len(self.domains)):
                pass
                self._io.write_u1(int(self.domains[i]))

            self._io.write_bytes(self.padding)


        def _check(self):
            if len(self.command) != 1:
                raise kaitaistruct.ConsistencyError(u"command", 1, len(self.command))
            if not self.command == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.command, None, u"/types/query_body/seq/0")
            if not self.num_domains <= self.capacity:
                raise kaitaistruct.ValidationGreaterThanError(self.capacity, self.num_domains, None, u"/types/query_body/seq/1")
            if len(self.domains) != self.num_domains:
                raise kaitaistruct.ConsistencyError(u"domains", self.num_domains, len(self.domains))
            for i in range(len(self.domains)):
                pass
                if not isinstance(self.domains[i], bulk_status.BulkStatus.Domain):
                    raise kaitaistruct.ValidationNotInEnumError(self.domains[i], None, u"/types/query_body/seq/2")

            if len(self.padding) != self.capacity - self.num_domains:
                raise kaitaistruct.ConsistencyError(u"padding", self.capacity - self.num_domains, len(self.padding))
            self._dirty = False

        @property
        def capacity(self):
            if hasattr(self, '_m_capacity'):
                return self._m_capacity

            self._m_capacity = 16
            return getattr(self, '_m_capacity', None)

        def _invalidate_capacity(self):
            del self._m_capacity

    class RandomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.RandomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.maximum = self._io.read_u1()
            self.minimum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.RandomSelection, self)._write__seq(io)
            self._io.write_u1(self.maximum)
            self._io.write_u1(self.minimum)


        def _check(self):
            self._dirty = False


    class Record(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H1771.Record, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(bulk_status.BulkStatus.Domain, self._io.read_u1())
            self.length = self._io.read_u1()
            _on = self.domain
            if _on == bulk_status.BulkStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.BulkStatusBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.ColourMode(True, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.BulkStatusFlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.indexed_parts:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.SwitchesReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.BulkStatusPowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.PowerOnReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.SegmentsReply(self.segment_count, self.group_size, _io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(self.length)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == bulk_status.BulkStatus.Domain.brightness:
                pass
                self.body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Domain.gradual:
                pass
                self.body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Domain.indexed_parts:
                pass
                self.body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Domain.power_on_behaviour:
                pass
                self.body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Domain.segments:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H1771.Record, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            self._io.write_u1(self.length)
            _on = self.domain
            if _on == bulk_status.BulkStatus.Domain.brightness:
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
            elif _on == bulk_status.BulkStatus.Domain.colour_mode:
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
            elif _on == bulk_status.BulkStatus.Domain.gradual:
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
            elif _on == bulk_status.BulkStatus.Domain.indexed_parts:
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
            elif _on == bulk_status.BulkStatus.Domain.power:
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
            elif _on == bulk_status.BulkStatus.Domain.power_on_behaviour:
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
            elif _on == bulk_status.BulkStatus.Domain.segments:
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
            if _on == bulk_status.BulkStatus.Domain.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == bulk_status.BulkStatus.Domain.colour_mode:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.combined != True:
                    raise kaitaistruct.ConsistencyError(u"body", True, self.body.combined)
            elif _on == bulk_status.BulkStatus.Domain.gradual:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == bulk_status.BulkStatus.Domain.indexed_parts:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == bulk_status.BulkStatus.Domain.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == bulk_status.BulkStatus.Domain.power_on_behaviour:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == bulk_status.BulkStatus.Domain.segments:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.segment_count != self.segment_count:
                    raise kaitaistruct.ConsistencyError(u"body", self.segment_count, self.body.segment_count)
                if self.body.group_size != self.group_size:
                    raise kaitaistruct.ConsistencyError(u"body", self.group_size, self.body.group_size)
            else:
                pass
                if len(self.body) != self.length:
                    raise kaitaistruct.ConsistencyError(u"body", self.length, len(self.body))
            self._dirty = False


    class Report(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Report, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.report = KaitaiStream.resolve_enum(lamp_reports.LampReports.Report, self._io.read_u1())
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail) or (self.report == lamp_reports.LampReports.Report.dreamview)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, self._io, u"/types/report/seq/0")
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.DetailReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupReport(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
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
            super(H1771.Report, self)._write__seq(io)
            self._io.write_u1(int(self.report))
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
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
            elif _on == lamp_reports.LampReports.Report.detail:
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
            elif _on == lamp_reports.LampReports.Report.dreamview:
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
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail) or (self.report == lamp_reports.LampReports.Report.dreamview)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, None, u"/types/report/seq/0")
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
                if len(self.body) != 17:
                    raise kaitaistruct.ConsistencyError(u"body", 17, len(self.body))
            self._dirty = False


    class SavedDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.SavedDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            if not self.code >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.code, self._io, u"/types/saved_diy/seq/0")
            if not self.code <= 240:
                raise kaitaistruct.ValidationGreaterThanError(240, self.code, self._io, u"/types/saved_diy/seq/0")
            self.padding = H1771.ZeroBody(self._io, self, self._root)
            self.padding._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.SavedDiy, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self.padding._write__seq(self._io)


        def _check(self):
            if not self.code >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.code, None, u"/types/saved_diy/seq/0")
            if not self.code <= 240:
                raise kaitaistruct.ValidationGreaterThanError(240, self.code, None, u"/types/saved_diy/seq/0")
            if self.padding._root != self._root:
                raise kaitaistruct.ConsistencyError(u"padding", self._root, self.padding._root)
            if self.padding._parent != self:
                raise kaitaistruct.ConsistencyError(u"padding", self, self.padding._parent)
            self._dirty = False


    class SceneReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.SceneReply, self)._write__seq(io)
            self._io.write_u2le(self.scene_id)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SceneWithMusic(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.SceneWithMusic, self).__init__(_io)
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
            super(H1771.SceneWithMusic, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self._io.write_u2le(self.music_code)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Section(ReadWriteKaitaiStruct):
        def __init__(self, first, _io=None, _parent=None, _root=None):
            super(H1771.Section, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.first = first

        def _read(self):
            self.enabled = self._io.read_u1()
            if not  ((self.enabled == 0) or (self.enabled == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.enabled, self._io, u"/types/section/seq/0")
            if self.enabled == 1:
                pass
                self.effect = self._io.read_u1()
                _ = self.effect
                if not ( ((_ >= 1) and (_ <= 4))  if self.first else  (( ((_ >= 1) and (_ <= 8)) ) or (_ == 10) or (_ == 11) or ( ((_ >= 13) and (_ <= 15)) )) ):
                    raise kaitaistruct.ValidationExprError(self.effect, self._io, u"/types/section/seq/1")

            if self.enabled == 1:
                pass
                self.speed = self._io.read_u1()
                if not self.speed <= 100:
                    raise kaitaistruct.ValidationGreaterThanError(100, self.speed, self._io, u"/types/section/seq/2")

            if self.has_parameter:
                pass
                self.parameter = self._io.read_u1()

            if self.paired:
                pass
                self.flag = self._io.read_u1()

            if self.temperature:
                pass
                self.kelvin = self._io.read_u2le()

            if self.has_background:
                pass
                self.background = shared_values.SharedValues.Rgb(self._io)
                self.background._read()

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass
                self.num_colours = self._io.read_u1()
                if not self.num_colours >= 1:
                    raise kaitaistruct.ValidationLessThanError(1, self.num_colours, self._io, u"/types/section/seq/7")
                if not self.num_colours <= 8:
                    raise kaitaistruct.ValidationGreaterThanError(8, self.num_colours, self._io, u"/types/section/seq/7")

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass
                self.colours = []
                for i in range(self.num_colours):
                    _t_colours = shared_values.SharedValues.Rgb(self._io)
                    try:
                        _t_colours._read()
                    finally:
                        self.colours.append(_t_colours)


            self.tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.enabled == 1:
                pass

            if self.enabled == 1:
                pass

            if self.has_parameter:
                pass

            if self.paired:
                pass

            if self.temperature:
                pass

            if self.has_background:
                pass
                self.background._fetch_instances()

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass
                for i in range(len(self.colours)):
                    pass
                    self.colours[i]._fetch_instances()




        def _write__seq(self, io=None):
            super(H1771.Section, self)._write__seq(io)
            self._io.write_u1(self.enabled)
            if self.enabled == 1:
                pass
                self._io.write_u1(self.effect)

            if self.enabled == 1:
                pass
                self._io.write_u1(self.speed)

            if self.has_parameter:
                pass
                self._io.write_u1(self.parameter)

            if self.paired:
                pass
                self._io.write_u1(self.flag)

            if self.temperature:
                pass
                self._io.write_u2le(self.kelvin)

            if self.has_background:
                pass
                self.background._write__seq(self._io)

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass
                self._io.write_u1(self.num_colours)

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass
                for i in range(len(self.colours)):
                    pass
                    self.colours[i]._write__seq(self._io)


            self._io.write_bytes(self.tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.enabled == 0) or (self.enabled == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.enabled, None, u"/types/section/seq/0")
            if self.enabled == 1:
                pass
                _ = self.effect
                if not ( ((_ >= 1) and (_ <= 4))  if self.first else  (( ((_ >= 1) and (_ <= 8)) ) or (_ == 10) or (_ == 11) or ( ((_ >= 13) and (_ <= 15)) )) ):
                    raise kaitaistruct.ValidationExprError(self.effect, None, u"/types/section/seq/1")

            if self.enabled == 1:
                pass
                if not self.speed <= 100:
                    raise kaitaistruct.ValidationGreaterThanError(100, self.speed, None, u"/types/section/seq/2")

            if self.has_parameter:
                pass

            if self.paired:
                pass

            if self.temperature:
                pass

            if self.has_background:
                pass

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass
                if not self.num_colours >= 1:
                    raise kaitaistruct.ValidationLessThanError(1, self.num_colours, None, u"/types/section/seq/7")
                if not self.num_colours <= 8:
                    raise kaitaistruct.ValidationGreaterThanError(8, self.num_colours, None, u"/types/section/seq/7")

            if  ((self.enabled == 1) and ((not (self.temperature)))) :
                pass
                if len(self.colours) != self.num_colours:
                    raise kaitaistruct.ConsistencyError(u"colours", self.num_colours, len(self.colours))
                for i in range(len(self.colours)):
                    pass


            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = (1 + len(self.tail)) + (0 if self.enabled == 0 else ((2 + int(self.has_parameter)) + int(self.paired)) + (2 if self.temperature else 1 + (self.num_colours + int(self.has_background)) * 3))
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size
        @property
        def has_background(self):
            if hasattr(self, '_m_has_background'):
                return self._m_has_background

            self._m_has_background =  ((self.enabled == 1) and ((not (self.first))) and (self.effect == 8)) 
            return getattr(self, '_m_has_background', None)

        def _invalidate_has_background(self):
            del self._m_has_background
        @property
        def has_parameter(self):
            if hasattr(self, '_m_has_parameter'):
                return self._m_has_parameter

            self._m_has_parameter =  ((self.temperature) or (self.paired) or ( ((self.enabled == 1) and ((not (self.first))) and (self.effect <= 5)) )) 
            return getattr(self, '_m_has_parameter', None)

        def _invalidate_has_parameter(self):
            del self._m_has_parameter
        @property
        def paired(self):
            if hasattr(self, '_m_paired'):
                return self._m_paired

            self._m_paired =  ((self.enabled == 1) and ((not (self.first))) and ( ((self.effect == 7) or (self.effect == 10) or (self.effect == 11)) )) 
            return getattr(self, '_m_paired', None)

        def _invalidate_paired(self):
            del self._m_paired
        @property
        def temperature(self):
            if hasattr(self, '_m_temperature'):
                return self._m_temperature

            self._m_temperature =  ((self.enabled == 1) and (self.effect == (1 if self.first else 15))) 
            return getattr(self, '_m_temperature', None)

        def _invalidate_temperature(self):
            del self._m_temperature

    class Sections(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Sections, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_first = self._io.read_u2le()
            self._raw_first = self._io.read_bytes(self.len_first)
            _io__raw_first = KaitaiStream(BytesIO(self._raw_first))
            self.first = H1771.Section(True, _io__raw_first, self, self._root)
            self.first._read()
            self.len_second = self._io.read_u2le()
            self._raw_second = self._io.read_bytes(self.len_second)
            _io__raw_second = KaitaiStream(BytesIO(self._raw_second))
            self.second = H1771.Section(False, _io__raw_second, self, self._root)
            self.second._read()
            self.tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.first._fetch_instances()
            self.second._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.Sections, self)._write__seq(io)
            self._io.write_u2le(self.len_first)
            _io__raw_first = KaitaiStream(BytesIO(bytearray(self.len_first)))
            self._io.add_child_stream(_io__raw_first)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_first))
            def handler(parent, _io__raw_first=_io__raw_first):
                self._raw_first = _io__raw_first.to_byte_array()
                if len(self._raw_first) != self.len_first:
                    raise kaitaistruct.ConsistencyError(u"raw(first)", self.len_first, len(self._raw_first))
                parent.write_bytes(self._raw_first)
            _io__raw_first.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.first._write__seq(_io__raw_first)
            self._io.write_u2le(self.len_second)
            _io__raw_second = KaitaiStream(BytesIO(bytearray(self.len_second)))
            self._io.add_child_stream(_io__raw_second)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_second))
            def handler(parent, _io__raw_second=_io__raw_second):
                self._raw_second = _io__raw_second.to_byte_array()
                if len(self._raw_second) != self.len_second:
                    raise kaitaistruct.ConsistencyError(u"raw(second)", self.len_second, len(self._raw_second))
                parent.write_bytes(self._raw_second)
            _io__raw_second.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.second._write__seq(_io__raw_second)
            self._io.write_bytes(self.tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.first._root != self._root:
                raise kaitaistruct.ConsistencyError(u"first", self._root, self.first._root)
            if self.first._parent != self:
                raise kaitaistruct.ConsistencyError(u"first", self, self.first._parent)
            if self.first.first != True:
                raise kaitaistruct.ConsistencyError(u"first", True, self.first.first)
            if self.second._root != self._root:
                raise kaitaistruct.ConsistencyError(u"second", self._root, self.second._root)
            if self.second._parent != self:
                raise kaitaistruct.ConsistencyError(u"second", self, self.second._parent)
            if self.second.first != False:
                raise kaitaistruct.ConsistencyError(u"second", False, self.second.first)
            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = ((2 * 2 + self.len_first) + self.len_second) + len(self.tail)
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size

    class SegmentMask(ReadWriteKaitaiStruct):
        """Least-significant-bit-first selection of logical segments, little endian over every byte the body has left; a lamp with few segments leaves the high bytes zero.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.SegmentMask, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.bits = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.SegmentMask, self)._write__seq(io)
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
            super(H1771.SegmentPageReply, self).__init__(_io)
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
                _t_segments = H1771.SegmentRecordReply(self._io, self, self._root)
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
            super(H1771.SegmentPageReply, self)._write__seq(io)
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
            super(H1771.SegmentQueryBody, self).__init__(_io)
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
            super(H1771.SegmentQueryBody, self)._write__seq(io)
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
            super(H1771.SegmentRecordReply, self).__init__(_io)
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
            super(H1771.SegmentRecordReply, self)._write__seq(io)
            self._io.write_u1(self.brightness)
            self.colour._write__seq(self._io)


        def _check(self):
            self._dirty = False


    class SegmentsReply(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H1771.SegmentsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.group = self._io.read_u1()
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, self._io, u"/types/segments_reply/seq/0")
            if not self.group <= ((self.segment_count + self.group_size) - 1) // self.group_size:
                raise kaitaistruct.ValidationGreaterThanError(((self.segment_count + self.group_size) - 1) // self.group_size, self.group, self._io, u"/types/segments_reply/seq/0")
            self.segments = []
            for i in range((self.group_size if self.group * self.group_size <= self.segment_count else self.segment_count - (self.group - 1) * self.group_size)):
                _t_segments = H1771.SegmentRecordReply(self._io, self, self._root)
                try:
                    _t_segments._read()
                finally:
                    self.segments.append(_t_segments)

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.segments)):
                pass
                self.segments[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H1771.SegmentsReply, self)._write__seq(io)
            self._io.write_u1(self.group)
            for i in range(len(self.segments)):
                pass
                self.segments[i]._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, None, u"/types/segments_reply/seq/0")
            if not self.group <= ((self.segment_count + self.group_size) - 1) // self.group_size:
                raise kaitaistruct.ValidationGreaterThanError(((self.segment_count + self.group_size) - 1) // self.group_size, self.group, None, u"/types/segments_reply/seq/0")
            if len(self.segments) != (self.group_size if self.group * self.group_size <= self.segment_count else self.segment_count - (self.group - 1) * self.group_size):
                raise kaitaistruct.ConsistencyError(u"segments", (self.group_size if self.group * self.group_size <= self.segment_count else self.segment_count - (self.group - 1) * self.group_size), len(self.segments))
            for i in range(len(self.segments)):
                pass
                if self.segments[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"segments", self._root, self.segments[i]._root)
                if self.segments[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"segments", self, self.segments[i]._parent)

            self._dirty = False


    class Setting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Setting, self).__init__(_io)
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
            super(H1771.Setting, self)._write__seq(io)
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


    class StaticBrightness(ReadWriteKaitaiStruct):
        """Segment-relative brightness, not the level of a white colour-temperature mode. It compounds with master brightness.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.StaticBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self._raw_mask = self._io.read_bytes_full()
            _io__raw_mask = KaitaiStream(BytesIO(self._raw_mask))
            self.mask = H1771.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.StaticBrightness, self)._write__seq(io)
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
            super(H1771.StaticCmd, self).__init__(_io)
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
                self.static_body = H1771.StaticBrightness(_io__raw_static_body, self, self._root)
                self.static_body._read()
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                self._raw_static_body = self._io.read_bytes(15)
                _io__raw_static_body = KaitaiStream(BytesIO(self._raw_static_body))
                self.static_body = H1771.StaticColour(_io__raw_static_body, self, self._root)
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
            super(H1771.StaticCmd, self)._write__seq(io)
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
            super(H1771.StaticColour, self).__init__(_io)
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
            self.mask = H1771.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()
            self.mask._fetch_instances()


        def _write__seq(self, io=None):
            super(H1771.StaticColour, self)._write__seq(io)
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


    class StaticMode(ReadWriteKaitaiStruct):
        def __init__(self, has_temperature, _io=None, _parent=None, _root=None):
            super(H1771.StaticMode, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.has_temperature = has_temperature

        def _read(self):
            self.sub = self._io.read_u1()
            if self.has_temperature:
                pass
                self.kelvin = self._io.read_s2be()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.has_temperature:
                pass



        def _write__seq(self, io=None):
            super(H1771.StaticMode, self)._write__seq(io)
            self._io.write_u1(self.sub)
            if self.has_temperature:
                pass
                self._io.write_s2be(self.kelvin)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.has_temperature:
                pass

            self._dirty = False


    class StatusQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.ModeQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.HardwareQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.SegmentQueryBody(1, _io__raw_body, self, self._root)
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
            elif _on == standard_queries.StandardQueries.Domain.firmware:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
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
            super(H1771.StatusQuery, self)._write__seq(io)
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
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module)) :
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
            elif _on == standard_queries.StandardQueries.Domain.firmware:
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
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.group_count != 1:
                    raise kaitaistruct.ConsistencyError(u"body", 1, self.body.group_count)
            else:
                pass
                if len(self.body) != 17:
                    raise kaitaistruct.ConsistencyError(u"body", 17, len(self.body))
            self._dirty = False


    class StatusReply(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H1771.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.indexed_parts) or (self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.ColourMode(False, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.MusicGroupReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.PayloadVersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.indexed_parts:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.FlagsReply(2, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.SegmentPageReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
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
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.indexed_parts:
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
            super(H1771.StatusReply, self)._write__seq(io)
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
            elif _on == standard_status.StandardStatus.Domain.indexed_parts:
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
            if not  ((self.domain == standard_status.StandardStatus.Domain.indexed_parts) or (self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module)) :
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
                if self.body.combined != False:
                    raise kaitaistruct.ConsistencyError(u"body", False, self.body.combined)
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
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.indexed_parts:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.num_parts != 2:
                    raise kaitaistruct.ConsistencyError(u"body", 2, self.body.num_parts)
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


    class SwitchesReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.SwitchesReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(4)
            self.part_2 = self._io.read_bits_int_be(1) != 0
            self.part_1 = self._io.read_bits_int_be(1) != 0
            self.part_0 = self._io.read_bits_int_be(1) != 0
            self.is_on = self._io.read_bits_int_be(1) != 0
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.SwitchesReply, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.unknown_flags)
            self._io.write_bits_int_be(1, int(self.part_2))
            self._io.write_bits_int_be(1, int(self.part_1))
            self._io.write_bits_int_be(1, int(self.part_0))
            self._io.write_bits_int_be(1, int(self.is_on))
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class UnknownSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.UnknownSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.parameters = self._io.read_bytes(2)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.UnknownSelection, self)._write__seq(io)
            self._io.write_bytes(self.parameters)


        def _check(self):
            if len(self.parameters) != 2:
                raise kaitaistruct.ConsistencyError(u"parameters", 2, len(self.parameters))
            self._dirty = False


    class UploadAck(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.UploadAck, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = self._io.read_u1()
            if not  ((self.opcode == 65) or (self.opcode == 2) or (self.opcode == 88)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, self._io, u"/types/upload_ack/seq/0")
            if  ((self.opcode == 65) or (self.opcode == 88)) :
                pass
                self.prefix = self._io.read_u1()

            self.status = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if  ((self.opcode == 65) or (self.opcode == 88)) :
                pass



        def _write__seq(self, io=None):
            super(H1771.UploadAck, self)._write__seq(io)
            self._io.write_u1(self.opcode)
            if  ((self.opcode == 65) or (self.opcode == 88)) :
                pass
                self._io.write_u1(self.prefix)

            self._io.write_u1(self.status)


        def _check(self):
            if not  ((self.opcode == 65) or (self.opcode == 2) or (self.opcode == 88)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, None, u"/types/upload_ack/seq/0")
            if  ((self.opcode == 65) or (self.opcode == 88)) :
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

    class UploadBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.layered_effect) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.LayeredEffect(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.Backlight(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.NativeBody(_io__raw_body, self, self._root)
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H1771.UploadBody, self)._write__seq(io)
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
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
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.layered_effect) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body)) :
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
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
            super(H1771.VersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.text_bytes = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H1771.VersionReply, self)._write__seq(io)
            self._io.write_bytes(self.text_bytes)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"text_bytes", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Write(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.Write, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.bulk) or (self.header == framing.Framing.Prefix.byte_index_upload)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/write/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.QueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.byte_index_upload:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = upload.Upload.FrameBody(_io__raw_body)
                self.body._read()
            elif _on == framing.Framing.Prefix.command:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H1771.StatusQuery(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(18)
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
            else:
                pass


        def _write__seq(self, io=None):
            super(H1771.Write, self)._write__seq(io)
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
            elif _on == framing.Framing.Prefix.byte_index_upload:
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
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.bulk) or (self.header == framing.Framing.Prefix.byte_index_upload)) :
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
            else:
                pass
                if len(self.body) != 18:
                    raise kaitaistruct.ConsistencyError(u"body", 18, len(self.body))
            self._dirty = False


    class ZeroBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H1771.ZeroBody, self).__init__(_io)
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
            super(H1771.ZeroBody, self)._write__seq(io)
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




H1771.ModeQuery.selector = b'\x01'
H1771.QueryBody.command = b'\x03'
H1771.Setting.unknown_tail = bytes(15)
H1771.HardwareQueryBody.selector = b'\x03'
H1771.FirstFrameReply.command = b'\x03'
H1771.FirstFrameReply.discriminator = b'\x00'

H1771.BacklightMode.body = H1771.Backlight
H1771.Backlight.layouts = {
    H1771.BacklightMode.rhythm: (H1771.BacklightRhythm, {'style': H1771.BacklightStyle}, 1),
    H1771.BacklightMode.expansion: (H1771.Empty, {}, 0),
    H1771.BacklightMode.piano: (H1771.Empty, {}, 0),
    H1771.BacklightMode.pulse: (H1771.Empty, {}, 0),
    H1771.BacklightMode.flowing: (H1771.Empty, {}, 0),
    H1771.BacklightMode.rolling: (H1771.Empty, {}, 0),
}
