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
from . import standard_queries
from . import standard_status
from . import upload
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H60b0(ReadWriteKaitaiStruct):
    """A floor lamp that projects ripples onto the ceiling and lights the room below."""

    class CommandOp(IntEnum):
        power = 1
        brightness = 4
        multi = 5
        part_enable = 48
        power_on_behaviour = 65
        dreamview_module = 96
        delete_preset = 119
        reorder_presets = 120

    class Light(IntEnum):
        top = 1
        side = 2
        white = 3

    class MusicStyle(IntEnum):
        dynamic = 0
        soft = 1

    class Positions(IntEnum):
        side = 255
        top = 256

    class ReadMode(IntEnum):
        scene = 4
        diy = 10
        whole = 13
        music = 19
        static = 44

    class SideMode(IntEnum):
        none = 0
        bloom = 48
        shiny = 49
        hopping = 51
        whirlwind = 80
        luminous = 81
        flowing_light = 83
        rhythm = 114
        combined = 130
        stippling = 131

    class SourceSetting(IntEnum):
        colour = 1
        brightness = 2
        ripple = 3

    class Subcommand(IntEnum):
        scene = 4
        diy = 10
        whole_static = 13
        music = 19
        source = 44
    def __init__(self, _io=None, _parent=None, _root=None):
        super(H60b0, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(H60b0, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class AckReply(ReadWriteKaitaiStruct):
        def __init__(self, protocol, _io=None, _parent=None, _root=None):
            super(H60b0.AckReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.protocol = protocol

        def _read(self):
            self.opcode = self._io.read_u1()
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass
                self.unknown_upload_prefix = self._io.read_u1()

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(H60b0.CommandOp.dreamview_module))) :
                pass
                self.module_setting = self._io.read_u1()

            self.status = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(H60b0.CommandOp.dreamview_module))) :
                pass



        def _write__seq(self, io=None):
            super(H60b0.AckReply, self)._write__seq(io)
            self._io.write_u1(self.opcode)
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass
                self._io.write_u1(self.unknown_upload_prefix)

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(H60b0.CommandOp.dreamview_module))) :
                pass
                self._io.write_u1(self.module_setting)

            self._io.write_u1(self.status)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(H60b0.CommandOp.dreamview_module))) :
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

    class Advanced(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Advanced, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.top_disabled = self._io.read_bytes(2)
            if not self.top_disabled == b"\x00\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00\x00", self.top_disabled, self._io, u"/types/advanced/seq/0")
            self.side_family = self._io.read_bytes(1)
            if not self.side_family == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.side_family, self._io, u"/types/advanced/seq/1")
            self.len_side = self._io.read_u1()
            self._raw_side = self._io.read_bytes(self.len_side)
            _io__raw_side = KaitaiStream(BytesIO(self._raw_side))
            self.side = H60b0.Whole(_io__raw_side, self, self._root)
            self.side._read()
            _ = self.side
            if not self.len_side == 3 + _.fade.num_colours * 3:
                raise kaitaistruct.ValidationExprError(self.side, self._io, u"/types/advanced/seq/3")
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.side._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.Advanced, self)._write__seq(io)
            self._io.write_bytes(self.top_disabled)
            self._io.write_bytes(self.side_family)
            self._io.write_u1(self.len_side)
            _io__raw_side = KaitaiStream(BytesIO(bytearray(self.len_side)))
            self._io.add_child_stream(_io__raw_side)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_side))
            def handler(parent, _io__raw_side=_io__raw_side):
                self._raw_side = _io__raw_side.to_byte_array()
                if len(self._raw_side) != self.len_side:
                    raise kaitaistruct.ConsistencyError(u"raw(side)", self.len_side, len(self._raw_side))
                parent.write_bytes(self._raw_side)
            _io__raw_side.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.side._write__seq(_io__raw_side)


        def _check(self):
            if len(self.top_disabled) != 2:
                raise kaitaistruct.ConsistencyError(u"top_disabled", 2, len(self.top_disabled))
            if not self.top_disabled == b"\x00\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00\x00", self.top_disabled, None, u"/types/advanced/seq/0")
            if len(self.side_family) != 1:
                raise kaitaistruct.ConsistencyError(u"side_family", 1, len(self.side_family))
            if not self.side_family == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.side_family, None, u"/types/advanced/seq/1")
            if self.side._root != self._root:
                raise kaitaistruct.ConsistencyError(u"side", self._root, self.side._root)
            if self.side._parent != self:
                raise kaitaistruct.ConsistencyError(u"side", self, self.side._parent)
            _ = self.side
            if not self.len_side == 3 + _.fade.num_colours * 3:
                raise kaitaistruct.ValidationExprError(self.side, None, u"/types/advanced/seq/3")
            self._dirty = False


    class Appearance(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Appearance, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.top_kelvin = self._io.read_u2be()
            self.ripple_speed = self._io.read_u1()
            self.bottom_kelvin = self._io.read_u2be()
            self.bottom_level = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.Appearance, self)._write__seq(io)
            self._io.write_u2be(self.top_kelvin)
            self._io.write_u1(self.ripple_speed)
            self._io.write_u2be(self.bottom_kelvin)
            self._io.write_u1(self.bottom_level)


        def _check(self):
            self._dirty = False


    class AppliedArea(ReadWriteKaitaiStruct):
        """Width 0 is the canonical encoding for width 10; 0x00 and 0xa0 are therefore both full width at index 0 but stay byte-distinct and must round-trip unchanged.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.AppliedArea, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.width_tenths = self._io.read_bits_int_be(4)
            self.start_tenths = self._io.read_bits_int_be(4)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.AppliedArea, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.width_tenths)
            self._io.write_bits_int_be(4, self.start_tenths)


        def _check(self):
            self._dirty = False


    class BleInfoReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.BleInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.device_id = self._io.read_bytes(8)
            self.firmware = H60b0.VersionTripletReply(self._io, self, self._root)
            self.firmware._read()
            self.hardware = H60b0.VersionTripletReply(self._io, self, self._root)
            self.hardware._read()
            self.dsp = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.firmware._fetch_instances()
            self.hardware._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.BleInfoReply, self)._write__seq(io)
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


    class BrightnessBlock(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.BrightnessBlock, self).__init__(_io)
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
            super(H60b0.BrightnessBlock, self)._write__seq(io)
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
            super(H60b0.BrightnessCmd, self).__init__(_io)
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
            super(H60b0.BrightnessCmd, self)._write__seq(io)
            self._io.write_u1(self.percent)


        def _check(self):
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, None, u"/types/brightness_cmd/seq/0")
            self._dirty = False


    class BrightnessReply(ReadWriteKaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.BrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class BulkPayload(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H60b0.BulkPayload, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.records = []
            i = 0
            while not self._io.is_eof():
                _t_records = H60b0.BulkRecord(self._io, self, self._root)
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
            super(H60b0.BulkPayload, self)._write__seq(io)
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


    class BulkRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.BulkRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(bulk_status.BulkStatus.Domain, self._io.read_u1())
            self.length = self._io.read_u1()
            _on = self.domain
            if _on == bulk_status.BulkStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.BulkStatusBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.ColourMode(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.device_info:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.DeviceInfoReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.BulkStatusPowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PowerOnReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.SegmentPageReply(9, 4, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.source_parts:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.Detail(_io__raw_body, self, self._root)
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
            elif _on == bulk_status.BulkStatus.Domain.device_info:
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
            elif _on == bulk_status.BulkStatus.Domain.source_parts:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H60b0.BulkRecord, self)._write__seq(io)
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
            elif _on == bulk_status.BulkStatus.Domain.device_info:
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
            elif _on == bulk_status.BulkStatus.Domain.source_parts:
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
            elif _on == bulk_status.BulkStatus.Domain.device_info:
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
                if self.body.segment_count != 9:
                    raise kaitaistruct.ConsistencyError(u"body", 9, self.body.segment_count)
                if self.body.group_size != 4:
                    raise kaitaistruct.ConsistencyError(u"body", 4, self.body.group_size)
            elif _on == bulk_status.BulkStatus.Domain.source_parts:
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


    class BulkStatusBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.BulkStatusBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.BulkStatusBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class BulkStatusFrameReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.BulkStatusFrameReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u1()
            _on = self.index
            if _on == 0:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.FirstFrameReply(_io__raw_body, self, self._root)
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
            super(H60b0.BulkStatusFrameReply, self)._write__seq(io)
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
            super(H60b0.BulkStatusPowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.BulkStatusPowerReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Colour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Colour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb_direct = shared_values.SharedValues.Rgb(self._io)
            self.rgb_direct._read()
            self.kelvin = self._io.read_u2be()
            self.rgb_preview = shared_values.SharedValues.Rgb(self._io)
            self.rgb_preview._read()
            self.unknown_tail = self._io.read_bytes(8)
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.Colour, self)._write__seq(io)
            self.rgb_direct._write__seq(self._io)
            self._io.write_u2be(self.kelvin)
            self.rgb_preview._write__seq(self._io)
            self._io.write_bytes(self.unknown_tail)


        def _check(self):
            if len(self.unknown_tail) != 8:
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 8, len(self.unknown_tail))
            self._dirty = False


    class ColourMode(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.ColourMode, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(H60b0.ReadMode, self._io.read_u1())
            if not isinstance(self.selector, H60b0.ReadMode):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, self._io, u"/types/colour_mode/seq/0")
            _on = self.selector
            if _on == H60b0.ReadMode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H60b0.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H60b0.ReadMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.ShortMusicReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == H60b0.ReadMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H60b0.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H60b0.ReadMode.static:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H60b0.SourceModeReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H60b0.ReadMode.whole:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H60b0.NamedModeReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.selector
            if _on == H60b0.ReadMode.diy:
                pass
                self.mode_body._fetch_instances()
            elif _on == H60b0.ReadMode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == H60b0.ReadMode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == H60b0.ReadMode.static:
                pass
                self.mode_body._fetch_instances()
            elif _on == H60b0.ReadMode.whole:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H60b0.ColourMode, self)._write__seq(io)
            self._io.write_u1(int(self.selector))
            _on = self.selector
            if _on == H60b0.ReadMode.diy:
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
            elif _on == H60b0.ReadMode.music:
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
            elif _on == H60b0.ReadMode.scene:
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
            elif _on == H60b0.ReadMode.static:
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
            elif _on == H60b0.ReadMode.whole:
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
            if not isinstance(self.selector, H60b0.ReadMode):
                raise kaitaistruct.ValidationNotInEnumError(self.selector, None, u"/types/colour_mode/seq/0")
            _on = self.selector
            if _on == H60b0.ReadMode.diy:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H60b0.ReadMode.music:
                pass
            elif _on == H60b0.ReadMode.scene:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H60b0.ReadMode.static:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H60b0.ReadMode.whole:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            else:
                pass
            self._dirty = False

        @property
        def mode(self):
            if hasattr(self, '_m_mode'):
                return self._m_mode

            self._m_mode = (H60b0.ReadMode.static if self.selector == H60b0.ReadMode.whole else self.selector)
            return getattr(self, '_m_mode', None)

        def _invalidate_mode(self):
            del self._m_mode

    class CombinedQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.CombinedQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.command = self._io.read_bytes(2)
            if not self.command == b"\x03\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x04", self.command, self._io, u"/types/combined_query/seq/0")
            self.domains = self._io.read_bytes(4)
            if not self.domains == b"\x41\xA5\x42\x2C":
                raise kaitaistruct.ValidationNotEqualError(b"\x41\xA5\x42\x2C", self.domains, self._io, u"/types/combined_query/seq/1")
            self.padding = H60b0.ZeroBody(self._io, self, self._root)
            self.padding._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.CombinedQuery, self)._write__seq(io)
            self._io.write_bytes(self.command)
            self._io.write_bytes(self.domains)
            self.padding._write__seq(self._io)


        def _check(self):
            if len(self.command) != 2:
                raise kaitaistruct.ConsistencyError(u"command", 2, len(self.command))
            if not self.command == b"\x03\x04":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x04", self.command, None, u"/types/combined_query/seq/0")
            if len(self.domains) != 4:
                raise kaitaistruct.ConsistencyError(u"domains", 4, len(self.domains))
            if not self.domains == b"\x41\xA5\x42\x2C":
                raise kaitaistruct.ValidationNotEqualError(b"\x41\xA5\x42\x2C", self.domains, None, u"/types/combined_query/seq/1")
            if self.padding._root != self._root:
                raise kaitaistruct.ConsistencyError(u"padding", self._root, self.padding._root)
            if self.padding._parent != self:
                raise kaitaistruct.ConsistencyError(u"padding", self, self.padding._parent)
            self._dirty = False


    class Command(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Command, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.source = KaitaiStream.resolve_enum(H60b0.Light, self._io.read_u1())
            if not isinstance(self.source, H60b0.Light):
                raise kaitaistruct.ValidationNotInEnumError(self.source, self._io, u"/types/command/seq/0")
            self.operation = KaitaiStream.resolve_enum(H60b0.SourceSetting, self._io.read_u1())
            _ = self.operation
            if not  ((_ == H60b0.SourceSetting.colour) or (_ == H60b0.SourceSetting.brightness) or ( ((_ == H60b0.SourceSetting.ripple) and (self.source == H60b0.Light.top)) )) :
                raise kaitaistruct.ValidationExprError(self.operation, self._io, u"/types/command/seq/1")
            if  ((self.source != H60b0.Light.white) and (self.operation == H60b0.SourceSetting.colour)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            if self.operation == H60b0.SourceSetting.colour:
                pass
                self.kelvin = self._io.read_u2be()

            if self.operation != H60b0.SourceSetting.colour:
                pass
                self.level = self._io.read_u1()
                _ = self.level
                if not (_ <= 100 if self.operation == H60b0.SourceSetting.ripple else  ((self.source != H60b0.Light.white) or ( ((_ >= 1) and (_ <= 100)) )) ):
                    raise kaitaistruct.ValidationExprError(self.level, self._io, u"/types/command/seq/4")

            if self.source == H60b0.Light.side:
                pass
                self.mask = self._io.read_u2le()
                if not self.mask >= 1:
                    raise kaitaistruct.ValidationLessThanError(1, self.mask, self._io, u"/types/command/seq/5")
                if not self.mask <= int(H60b0.Positions.side):
                    raise kaitaistruct.ValidationGreaterThanError(int(H60b0.Positions.side), self.mask, self._io, u"/types/command/seq/5")

            self.padding = self._io.read_bytes(self.len_padding)
            self._dirty = False


        def _fetch_instances(self):
            pass
            if  ((self.source != H60b0.Light.white) and (self.operation == H60b0.SourceSetting.colour)) :
                pass
                self.rgb._fetch_instances()

            if self.operation == H60b0.SourceSetting.colour:
                pass

            if self.operation != H60b0.SourceSetting.colour:
                pass

            if self.source == H60b0.Light.side:
                pass



        def _write__seq(self, io=None):
            super(H60b0.Command, self)._write__seq(io)
            self._io.write_u1(int(self.source))
            self._io.write_u1(int(self.operation))
            if  ((self.source != H60b0.Light.white) and (self.operation == H60b0.SourceSetting.colour)) :
                pass
                self.rgb._write__seq(self._io)

            if self.operation == H60b0.SourceSetting.colour:
                pass
                self._io.write_u2be(self.kelvin)

            if self.operation != H60b0.SourceSetting.colour:
                pass
                self._io.write_u1(self.level)

            if self.source == H60b0.Light.side:
                pass
                self._io.write_u2le(self.mask)

            self._io.write_bytes(self.padding)


        def _check(self):
            if not isinstance(self.source, H60b0.Light):
                raise kaitaistruct.ValidationNotInEnumError(self.source, None, u"/types/command/seq/0")
            _ = self.operation
            if not  ((_ == H60b0.SourceSetting.colour) or (_ == H60b0.SourceSetting.brightness) or ( ((_ == H60b0.SourceSetting.ripple) and (self.source == H60b0.Light.top)) )) :
                raise kaitaistruct.ValidationExprError(self.operation, None, u"/types/command/seq/1")
            if  ((self.source != H60b0.Light.white) and (self.operation == H60b0.SourceSetting.colour)) :
                pass

            if self.operation == H60b0.SourceSetting.colour:
                pass

            if self.operation != H60b0.SourceSetting.colour:
                pass
                _ = self.level
                if not (_ <= 100 if self.operation == H60b0.SourceSetting.ripple else  ((self.source != H60b0.Light.white) or ( ((_ >= 1) and (_ <= 100)) )) ):
                    raise kaitaistruct.ValidationExprError(self.level, None, u"/types/command/seq/4")

            if self.source == H60b0.Light.side:
                pass
                if not self.mask >= 1:
                    raise kaitaistruct.ValidationLessThanError(1, self.mask, None, u"/types/command/seq/5")
                if not self.mask <= int(H60b0.Positions.side):
                    raise kaitaistruct.ValidationGreaterThanError(int(H60b0.Positions.side), self.mask, None, u"/types/command/seq/5")

            if len(self.padding) != self.len_padding:
                raise kaitaistruct.ConsistencyError(u"padding", self.len_padding, len(self.padding))
            self._dirty = False

        @property
        def len_padding(self):
            if hasattr(self, '_m_len_padding'):
                return self._m_len_padding

            self._m_len_padding = (14 - ((2 if self.source == H60b0.Light.white else 5) if self.operation == H60b0.SourceSetting.colour else 1)) - (2 if self.source == H60b0.Light.side else 0)
            return getattr(self, '_m_len_padding', None)

        def _invalidate_len_padding(self):
            del self._m_len_padding

    class CommandWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(H60b0.CommandOp, self._io.read_u1())
            if not isinstance(self.opcode, H60b0.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H60b0.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.BrightnessCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H60b0.CommandOp.delete_preset:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.DeletePreset(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H60b0.CommandOp.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupCommand(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H60b0.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H60b0.CommandOp.part_enable:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.Enable(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H60b0.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PowerCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H60b0.CommandOp.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.Setting(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H60b0.CommandOp.reorder_presets:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.ReorderPresets(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            _ = self.body
            if not  ((self.opcode != H60b0.CommandOp.part_enable) or ( ((_.part >= 1) and (_.part <= 3)) )) :
                raise kaitaistruct.ValidationExprError(self.body, self._io, u"/types/command_write/seq/1")
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.opcode
            if _on == H60b0.CommandOp.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H60b0.CommandOp.delete_preset:
                pass
                self.body._fetch_instances()
            elif _on == H60b0.CommandOp.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == H60b0.CommandOp.multi:
                pass
                self.body._fetch_instances()
            elif _on == H60b0.CommandOp.part_enable:
                pass
                self.body._fetch_instances()
            elif _on == H60b0.CommandOp.power:
                pass
                self.body._fetch_instances()
            elif _on == H60b0.CommandOp.power_on_behaviour:
                pass
                self.body._fetch_instances()
            elif _on == H60b0.CommandOp.reorder_presets:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H60b0.CommandWrite, self)._write__seq(io)
            self._io.write_u1(int(self.opcode))
            _on = self.opcode
            if _on == H60b0.CommandOp.brightness:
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
            elif _on == H60b0.CommandOp.delete_preset:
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
            elif _on == H60b0.CommandOp.dreamview_module:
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
            elif _on == H60b0.CommandOp.multi:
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
            elif _on == H60b0.CommandOp.part_enable:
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
            elif _on == H60b0.CommandOp.power:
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
            elif _on == H60b0.CommandOp.power_on_behaviour:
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
            elif _on == H60b0.CommandOp.reorder_presets:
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
            if not isinstance(self.opcode, H60b0.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, None, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H60b0.CommandOp.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H60b0.CommandOp.delete_preset:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H60b0.CommandOp.dreamview_module:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H60b0.CommandOp.multi:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H60b0.CommandOp.part_enable:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H60b0.CommandOp.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H60b0.CommandOp.power_on_behaviour:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H60b0.CommandOp.reorder_presets:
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
            if not  ((self.opcode != H60b0.CommandOp.part_enable) or ( ((_.part >= 1) and (_.part <= 3)) )) :
                raise kaitaistruct.ValidationExprError(self.body, None, u"/types/command_write/seq/1")
            self._dirty = False


    class CustomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.CustomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.piece_ics = self._io.read_u1()
            self.gap_ics = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.CustomSelection, self)._write__seq(io)
            self._io.write_u1(self.piece_ics)
            self._io.write_u1(self.gap_ics)


        def _check(self):
            self._dirty = False


    class DeletePreset(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.DeletePreset, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_code = self._io.read_u2le()
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.DeletePreset, self)._write__seq(io)
            self._io.write_u2le(self.scene_code)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Detail(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Detail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.switches = H60b0.Flags(self._io, self, self._root)
            self.switches._read()
            self.appearance = H60b0.Appearance(self._io, self, self._root)
            self.appearance._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.switches._fetch_instances()
            self.appearance._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.Detail, self)._write__seq(io)
            self.switches._write__seq(self._io)
            self.appearance._write__seq(self._io)


        def _check(self):
            if self.switches._root != self._root:
                raise kaitaistruct.ConsistencyError(u"switches", self._root, self.switches._root)
            if self.switches._parent != self:
                raise kaitaistruct.ConsistencyError(u"switches", self, self.switches._parent)
            if self.appearance._root != self._root:
                raise kaitaistruct.ConsistencyError(u"appearance", self._root, self.appearance._root)
            if self.appearance._parent != self:
                raise kaitaistruct.ConsistencyError(u"appearance", self, self.appearance._parent)
            self._dirty = False


    class DeviceInfoReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.DeviceInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(bulk_status.BulkStatus.DeviceInfoKind, self._io.read_u1())
            _on = self.selector
            if _on == bulk_status.BulkStatus.DeviceInfoKind.ble:
                pass
                self._raw_detail = self._io.read_bytes_full()
                _io__raw_detail = KaitaiStream(BytesIO(self._raw_detail))
                self.detail = H60b0.BleInfoReply(_io__raw_detail, self, self._root)
                self.detail._read()
            elif _on == bulk_status.BulkStatus.DeviceInfoKind.wifi:
                pass
                self._raw_detail = self._io.read_bytes_full()
                _io__raw_detail = KaitaiStream(BytesIO(self._raw_detail))
                self.detail = H60b0.WifiInfoReply(_io__raw_detail, self, self._root)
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
            super(H60b0.DeviceInfoReply, self)._write__seq(io)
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


    class Distribution(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Distribution, self).__init__(_io)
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
            super(H60b0.Distribution, self)._write__seq(io)
            self._io.write_bits_int_be(1, int(self.backwards))
            self._io.write_bits_int_be(3, self.unknown_extensions)
            self._io.write_bits_int_be(4, self.method)


        def _check(self):
            self._dirty = False


    class DiyReply(ReadWriteKaitaiStruct):
        """The reference reads a signed number. Keep its unsigned wire identity for comparison with outgoing selectors."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.DiyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.signed_code = self._io.read_s2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.DiyReply, self)._write__seq(io)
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

    class EffectLayer(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.EffectLayer, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.applied_area = H60b0.AppliedArea(self._io, self, self._root)
            self.applied_area._read()
            self.selection = H60b0.LayerSelection(self._io, self, self._root)
            self.selection._read()
            self.layer_flags = H60b0.LayerFlags(self._io, self, self._root)
            self.layer_flags._read()
            self.num_brightness_blocks = self._io.read_u1()
            self.brightness_blocks = []
            for i in range(self.num_brightness_blocks):
                _t_brightness_blocks = H60b0.BrightnessBlock(self._io, self, self._root)
                try:
                    _t_brightness_blocks._read()
                finally:
                    self.brightness_blocks.append(_t_brightness_blocks)

            self.distribution = H60b0.Distribution(self._io, self, self._root)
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

            self.selected_area_movement = H60b0.Movement(self._io, self, self._root)
            self.selected_area_movement._read()
            self.overall_movement = H60b0.Movement(self._io, self, self._root)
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
            super(H60b0.EffectLayer, self)._write__seq(io)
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
            super(H60b0.Empty, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            pass
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.Empty, self)._write__seq(io)


        def _check(self):
            self._dirty = False


    class Enable(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Enable, self).__init__(_io)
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
            super(H60b0.Enable, self)._write__seq(io)
            self._io.write_u1(self.part)
            self._io.write_u1(self.enabled)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.enabled == 0) or (self.enabled == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.enabled, None, u"/types/enable/seq/1")
            self._dirty = False


    class FadeSelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.FadeSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            if not self.code >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.code, self._io, u"/types/fade_selector/seq/0")
            if not self.code <= 240:
                raise kaitaistruct.ValidationGreaterThanError(240, self.code, self._io, u"/types/fade_selector/seq/0")
            self.padding = H60b0.ZeroBody(self._io, self, self._root)
            self.padding._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.FadeSelector, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self.padding._write__seq(self._io)


        def _check(self):
            if not self.code >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.code, None, u"/types/fade_selector/seq/0")
            if not self.code <= 240:
                raise kaitaistruct.ValidationGreaterThanError(240, self.code, None, u"/types/fade_selector/seq/0")
            if self.padding._root != self._root:
                raise kaitaistruct.ConsistencyError(u"padding", self._root, self.padding._root)
            if self.padding._parent != self:
                raise kaitaistruct.ConsistencyError(u"padding", self, self.padding._parent)
            self._dirty = False


    class FirstFrameReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.FirstFrameReply, self).__init__(_io)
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
            super(H60b0.FirstFrameReply, self)._write__seq(io)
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


    class Flags(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Flags, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_bits_int_be(1) != 0
            self.part_1 = self._io.read_bits_int_be(1) != 0
            self.part_2 = self._io.read_bits_int_be(1) != 0
            self.part_3 = self._io.read_bits_int_be(1) != 0
            self.unknown = self._io.read_bits_int_be(4)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.Flags, self)._write__seq(io)
            self._io.write_bits_int_be(1, int(self.is_on))
            self._io.write_bits_int_be(1, int(self.part_1))
            self._io.write_bits_int_be(1, int(self.part_2))
            self._io.write_bits_int_be(1, int(self.part_3))
            self._io.write_bits_int_be(4, self.unknown)


        def _check(self):
            self._dirty = False


    class HoppingRange(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.HoppingRange, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.base_colour = shared_values.SharedValues.Rgb(self._io)
            self.base_colour._read()
            self.relative_brightness = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.length_min = self._io.read_u1()
            self.length_max = self._io.read_u1()
            self.count_min = self._io.read_u1()
            self.count_max = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.base_colour._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.HoppingRange, self)._write__seq(io)
            self.base_colour._write__seq(self._io)
            self._io.write_u1(self.relative_brightness)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.length_min)
            self._io.write_u1(self.length_max)
            self._io.write_u1(self.count_min)
            self._io.write_u1(self.count_max)


        def _check(self):
            self._dirty = False


    class LampReportsBrightnessReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.LampReportsBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.LampReportsBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class LayerFlags(ReadWriteKaitaiStruct):
        """Brightness algorithm 0..2 and brightness type 0..3; other values are preserved."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.LayerFlags, self).__init__(_io)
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
            super(H60b0.LayerFlags, self)._write__seq(io)
            self._io.write_bits_int_be(4, self.brightness_algorithm)
            self._io.write_bits_int_be(2, self.unknown_type_high)
            self._io.write_bits_int_be(1, int(self.brightness_gradient))
            self._io.write_bits_int_be(1, int(self.unknown_type_low))


        def _check(self):
            self._dirty = False


    class LayerRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.LayerRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H60b0.EffectLayer(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.LayerRecord, self)._write__seq(io)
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
            super(H60b0.LayerSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.select_type = KaitaiStream.resolve_enum(shared_values.SharedValues.SelectType, self._io.read_u1())
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                self.parameters = H60b0.CustomSelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                self.parameters = H60b0.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                self.parameters = H60b0.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                self.parameters = H60b0.RandomSelection(self._io, self, self._root)
                self.parameters._read()
            else:
                pass
                self.parameters = H60b0.UnknownSelection(self._io, self, self._root)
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
            super(H60b0.LayerSelection, self)._write__seq(io)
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
            super(H60b0.LayeredEffect, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = H60b0.LayerRecord(self._io, self, self._root)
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
            super(H60b0.LayeredEffect, self)._write__seq(io)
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

    class Movement(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Movement, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.flags = H60b0.MovementFlags(self._io, self, self._root)
            self.flags._read()
            self.interval = self._io.read_u1()
            self.speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.flags._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.Movement, self)._write__seq(io)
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
            super(H60b0.MovementFlags, self).__init__(_io)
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
            super(H60b0.MovementFlags, self)._write__seq(io)
            self._io.write_bits_int_be(3, self.unknown_high)
            self._io.write_bits_int_be(1, int(self.enabled))
            self._io.write_bits_int_be(1, int(self.unknown_middle))
            self._io.write_bits_int_be(1, int(self.enter_exit_effect))
            self._io.write_bits_int_be(2, self.direction)


        def _check(self):
            self._dirty = False


    class Multi(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(H60b0.Subcommand, self._io.read_u1())
            if not isinstance(self.sub, H60b0.Subcommand):
                raise kaitaistruct.ValidationNotInEnumError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == H60b0.Subcommand.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H60b0.FadeSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == H60b0.Subcommand.music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H60b0.MusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == H60b0.Subcommand.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H60b0.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == H60b0.Subcommand.source:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H60b0.Command(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == H60b0.Subcommand.whole_static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H60b0.Colour(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            else:
                pass
                self.sub_body = self._io.read_bytes(16)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.sub
            if _on == H60b0.Subcommand.diy:
                pass
                self.sub_body._fetch_instances()
            elif _on == H60b0.Subcommand.music:
                pass
                self.sub_body._fetch_instances()
            elif _on == H60b0.Subcommand.scene:
                pass
                self.sub_body._fetch_instances()
            elif _on == H60b0.Subcommand.source:
                pass
                self.sub_body._fetch_instances()
            elif _on == H60b0.Subcommand.whole_static:
                pass
                self.sub_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H60b0.Multi, self)._write__seq(io)
            self._io.write_u1(int(self.sub))
            _on = self.sub
            if _on == H60b0.Subcommand.diy:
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
            elif _on == H60b0.Subcommand.music:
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
            elif _on == H60b0.Subcommand.scene:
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
            elif _on == H60b0.Subcommand.source:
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
            elif _on == H60b0.Subcommand.whole_static:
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
            if not isinstance(self.sub, H60b0.Subcommand):
                raise kaitaistruct.ValidationNotInEnumError(self.sub, None, u"/types/multi/seq/0")
            _on = self.sub
            if _on == H60b0.Subcommand.diy:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == H60b0.Subcommand.music:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == H60b0.Subcommand.scene:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == H60b0.Subcommand.source:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == H60b0.Subcommand.whole_static:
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
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.MusicBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._should_write_mode = False
            self.mode__enabled = True

        def _read(self):
            _on = self.mode
            if _on == H60b0.SideMode.combined:
                pass
                self.effect = H60b0.SidePair(self._io, self, self._root)
                self.effect._read()
            else:
                pass
                self.effect = H60b0.Side(self._io, self, self._root)
                self.effect._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.mode
            if _on == H60b0.SideMode.combined:
                pass
                self.effect._fetch_instances()
            else:
                pass
                self.effect._fetch_instances()
            _ = self.mode
            if hasattr(self, '_m_mode'):
                pass



        def _write__seq(self, io=None):
            super(H60b0.MusicBody, self)._write__seq(io)
            self._should_write_mode = self.mode__enabled
            _on = self.mode
            if _on == H60b0.SideMode.combined:
                pass
                if self.effect._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"effect", self._root, self.effect._root)
                if self.effect._parent != self:
                    raise kaitaistruct.ConsistencyError(u"effect", self, self.effect._parent)
                self.effect._write__seq(self._io)
            else:
                pass
                if self.effect._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"effect", self._root, self.effect._root)
                if self.effect._parent != self:
                    raise kaitaistruct.ConsistencyError(u"effect", self, self.effect._parent)
                self.effect._write__seq(self._io)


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
            self._m_mode = KaitaiStream.resolve_enum(H60b0.SideMode, self._io.read_u1())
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


    class MusicGroupCommand(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.MusicGroupCommand, self).__init__(_io)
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
                self.body = H60b0.MusicGroupLevel(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupConnection(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupFlag(_io__raw_body, self, self._root)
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
            super(H60b0.MusicGroupCommand, self)._write__seq(io)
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
            super(H60b0.MusicGroupConnection, self).__init__(_io)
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
            super(H60b0.MusicGroupConnection, self)._write__seq(io)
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
            super(H60b0.MusicGroupConnections, self).__init__(_io)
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
            super(H60b0.MusicGroupConnections, self)._write__seq(io)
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
            super(H60b0.MusicGroupFlag, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.MusicGroupFlag, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MusicGroupLevel(ReadWriteKaitaiStruct):
        """Sets one position's brightness; position 0 is the lamp itself, or the whole group with one brightness."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.MusicGroupLevel, self).__init__(_io)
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
            super(H60b0.MusicGroupLevel, self)._write__seq(io)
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
            super(H60b0.MusicGroupLevels, self).__init__(_io)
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
            super(H60b0.MusicGroupLevels, self)._write__seq(io)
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
            super(H60b0.MusicGroupQuery, self).__init__(_io)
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
            super(H60b0.MusicGroupQuery, self)._write__seq(io)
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
            super(H60b0.MusicGroupReply, self).__init__(_io)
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
                self.body = H60b0.MusicGroupLevels(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupConnections(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupFlag(_io__raw_body, self, self._root)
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
            super(H60b0.MusicGroupReply, self)._write__seq(io)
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
            super(H60b0.MusicGroupReport, self).__init__(_io)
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
            super(H60b0.MusicGroupReport, self)._write__seq(io)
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
            super(H60b0.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H60b0.SideMode, self._io.read_u1())
            if not isinstance(self.mode, H60b0.SideMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/music_selector/seq/0")
            self.sensitivity = self._io.read_u1()
            self.padding = H60b0.ZeroBody(self._io, self, self._root)
            self.padding._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.MusicSelector, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self._io.write_u1(self.sensitivity)
            self.padding._write__seq(self._io)


        def _check(self):
            if not isinstance(self.mode, H60b0.SideMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/music_selector/seq/0")
            if self.padding._root != self._root:
                raise kaitaistruct.ConsistencyError(u"padding", self._root, self.padding._root)
            if self.padding._parent != self:
                raise kaitaistruct.ConsistencyError(u"padding", self, self.padding._parent)
            self._dirty = False


    class NamedModeReply(ReadWriteKaitaiStruct):
        """The colours of each light source arrive in their own reply."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.NamedModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.NamedModeReply, self)._write__seq(io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Notify(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H60b0.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.BulkStatusFrameReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.byte_index_upload:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.UploadAck(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.StatusReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.Report(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.AckReply(int(self.header), _io__raw_body, self, self._root)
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
            super(H60b0.Notify, self)._write__seq(io)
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
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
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


    class Palette(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Palette, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.speed = self._io.read_u1()
            if not self.speed >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.speed, self._io, u"/types/palette/seq/0")
            if not self.speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.speed, self._io, u"/types/palette/seq/0")
            self.num_colours = self._io.read_u1()
            if not self.num_colours >= 2:
                raise kaitaistruct.ValidationLessThanError(2, self.num_colours, self._io, u"/types/palette/seq/1")
            if not self.num_colours <= 8:
                raise kaitaistruct.ValidationGreaterThanError(8, self.num_colours, self._io, u"/types/palette/seq/1")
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
            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H60b0.Palette, self)._write__seq(io)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.num_colours)
            for i in range(len(self.colours)):
                pass
                self.colours[i]._write__seq(self._io)



        def _check(self):
            if not self.speed >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.speed, None, u"/types/palette/seq/0")
            if not self.speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.speed, None, u"/types/palette/seq/0")
            if not self.num_colours >= 2:
                raise kaitaistruct.ValidationLessThanError(2, self.num_colours, None, u"/types/palette/seq/1")
            if not self.num_colours <= 8:
                raise kaitaistruct.ValidationGreaterThanError(8, self.num_colours, None, u"/types/palette/seq/1")
            if len(self.colours) != self.num_colours:
                raise kaitaistruct.ConsistencyError(u"colours", self.num_colours, len(self.colours))
            for i in range(len(self.colours)):
                pass

            self._dirty = False


    class PowerCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.PowerCmd, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class PowerOnReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PowerOnReply, self).__init__(_io)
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
            super(H60b0.PowerOnReply, self)._write__seq(io)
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
            super(H60b0.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.PowerReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PresetColour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetColour, self).__init__(_io)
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
            super(H60b0.PresetColour, self)._write__seq(io)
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


    class PresetColoursReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetColoursReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.group = self._io.read_u1()
            self._raw_colours = []
            self.colours = []
            for i in range(4):
                self._raw_colours.append(self._io.read_bytes(4))
                _io__raw_colours = KaitaiStream(BytesIO(self._raw_colours[i]))
                _t_colours = H60b0.PresetColour(_io__raw_colours, self, self._root)
                try:
                    _t_colours._read()
                finally:
                    self.colours.append(_t_colours)

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H60b0.PresetColoursReply, self)._write__seq(io)
            self._io.write_u1(self.group)
            self._raw_colours = []
            for i in range(len(self.colours)):
                pass
                _io__raw_colours = KaitaiStream(BytesIO(bytearray(4)))
                self._io.add_child_stream(_io__raw_colours)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (4))
                def handler(parent, _io__raw_colours=_io__raw_colours, i=i):
                    self._raw_colours.append(_io__raw_colours.to_byte_array())
                    if len(self._raw_colours[i]) != 4:
                        raise kaitaistruct.ConsistencyError(u"raw(colours)", 4, len(self._raw_colours[i]))
                    parent.write_bytes(self._raw_colours[i])
                _io__raw_colours.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.colours[i]._write__seq(_io__raw_colours)



        def _check(self):
            if len(self.colours) != 4:
                raise kaitaistruct.ConsistencyError(u"colours", 4, len(self.colours))
            for i in range(len(self.colours)):
                pass
                if self.colours[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"colours", self._root, self.colours[i]._root)
                if self.colours[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"colours", self, self.colours[i]._parent)

            self._dirty = False


    class PresetCountReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetCountReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_colours = self._io.read_u1()
            self.num_scenes = self._io.read_u1()
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.PresetCountReply, self)._write__seq(io)
            self._io.write_u1(self.num_colours)
            self._io.write_u1(self.num_scenes)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PresetEdit(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetEdit, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            if not  ((self.kind == 1) or (self.kind == 2)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.kind, self._io, u"/types/preset_edit/seq/0")
            if self.kind == 1:
                pass
                self.scene = H60b0.PresetSceneAdd(self._io, self, self._root)
                self.scene._read()

            if self.kind == 2:
                pass
                self.num_colours = self._io.read_u1()

            if self.kind == 2:
                pass
                self.colours = []
                for i in range(self.num_colours):
                    _t_colours = H60b0.PresetColour(self._io, self, self._root)
                    try:
                        _t_colours._read()
                    finally:
                        self.colours.append(_t_colours)


            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.kind == 1:
                pass
                self.scene._fetch_instances()

            if self.kind == 2:
                pass

            if self.kind == 2:
                pass
                for i in range(len(self.colours)):
                    pass
                    self.colours[i]._fetch_instances()




        def _write__seq(self, io=None):
            super(H60b0.PresetEdit, self)._write__seq(io)
            self._io.write_u1(self.kind)
            if self.kind == 1:
                pass
                self.scene._write__seq(self._io)

            if self.kind == 2:
                pass
                self._io.write_u1(self.num_colours)

            if self.kind == 2:
                pass
                for i in range(len(self.colours)):
                    pass
                    self.colours[i]._write__seq(self._io)




        def _check(self):
            if not  ((self.kind == 1) or (self.kind == 2)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.kind, None, u"/types/preset_edit/seq/0")
            if self.kind == 1:
                pass
                if self.scene._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"scene", self._root, self.scene._root)
                if self.scene._parent != self:
                    raise kaitaistruct.ConsistencyError(u"scene", self, self.scene._parent)

            if self.kind == 2:
                pass

            if self.kind == 2:
                pass
                if len(self.colours) != self.num_colours:
                    raise kaitaistruct.ConsistencyError(u"colours", self.num_colours, len(self.colours))
                for i in range(len(self.colours)):
                    pass
                    if self.colours[i]._root != self._root:
                        raise kaitaistruct.ConsistencyError(u"colours", self._root, self.colours[i]._root)
                    if self.colours[i]._parent != self:
                        raise kaitaistruct.ConsistencyError(u"colours", self, self.colours[i]._parent)


            self._dirty = False


    class PresetPageQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetPageQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.group = self._io.read_u1()
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, self._io, u"/types/preset_page_query/seq/0")
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.PresetPageQuery, self)._write__seq(io)
            self._io.write_u1(self.group)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.group >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.group, None, u"/types/preset_page_query/seq/0")
            self._dirty = False


    class PresetScene(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_code = self._io.read_u2le()
            self.music_code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.PresetScene, self)._write__seq(io)
            self._io.write_u2le(self.scene_code)
            self._io.write_u2le(self.music_code)


        def _check(self):
            self._dirty = False


    class PresetSceneAdd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetSceneAdd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene = H60b0.PresetScene(self._io, self, self._root)
            self.scene._read()
            self.subtype = self._io.read_u1()
            if not  ((self.subtype == 10) or (self.subtype == 90) or (self.subtype == 255)) :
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
            self.scene._fetch_instances()
            if self.subtype != 255:
                pass

            if self.subtype != 255:
                pass



        def _write__seq(self, io=None):
            super(H60b0.PresetSceneAdd, self)._write__seq(io)
            self.scene._write__seq(self._io)
            self._io.write_u1(self.subtype)
            if self.subtype != 255:
                pass
                self._io.write_u2le(self.len_data)

            if self.subtype != 255:
                pass
                self._io.write_bytes(self.data)



        def _check(self):
            if self.scene._root != self._root:
                raise kaitaistruct.ConsistencyError(u"scene", self._root, self.scene._root)
            if self.scene._parent != self:
                raise kaitaistruct.ConsistencyError(u"scene", self, self.scene._parent)
            if not  ((self.subtype == 10) or (self.subtype == 90) or (self.subtype == 255)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, None, u"/types/preset_scene_add/seq/1")
            if self.subtype != 255:
                pass

            if self.subtype != 255:
                pass
                if len(self.data) != self.len_data:
                    raise kaitaistruct.ConsistencyError(u"data", self.len_data, len(self.data))

            self._dirty = False


    class PresetScenesReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.PresetScenesReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.group = self._io.read_u1()
            self._raw_scenes = []
            self.scenes = []
            for i in range(4):
                self._raw_scenes.append(self._io.read_bytes(4))
                _io__raw_scenes = KaitaiStream(BytesIO(self._raw_scenes[i]))
                _t_scenes = H60b0.PresetScene(_io__raw_scenes, self, self._root)
                try:
                    _t_scenes._read()
                finally:
                    self.scenes.append(_t_scenes)

            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.scenes)):
                pass
                self.scenes[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H60b0.PresetScenesReply, self)._write__seq(io)
            self._io.write_u1(self.group)
            self._raw_scenes = []
            for i in range(len(self.scenes)):
                pass
                _io__raw_scenes = KaitaiStream(BytesIO(bytearray(4)))
                self._io.add_child_stream(_io__raw_scenes)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (4))
                def handler(parent, _io__raw_scenes=_io__raw_scenes, i=i):
                    self._raw_scenes.append(_io__raw_scenes.to_byte_array())
                    if len(self._raw_scenes[i]) != 4:
                        raise kaitaistruct.ConsistencyError(u"raw(scenes)", 4, len(self._raw_scenes[i]))
                    parent.write_bytes(self._raw_scenes[i])
                _io__raw_scenes.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.scenes[i]._write__seq(_io__raw_scenes)

            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.scenes) != 4:
                raise kaitaistruct.ConsistencyError(u"scenes", 4, len(self.scenes))
            for i in range(len(self.scenes)):
                pass
                if self.scenes[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"scenes", self._root, self.scenes[i]._root)
                if self.scenes[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"scenes", self, self.scenes[i]._parent)

            self._dirty = False


    class QuantitySelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.QuantitySelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.quantity = self._io.read_u2be()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.QuantitySelection, self)._write__seq(io)
            self._io.write_u2be(self.quantity)


        def _check(self):
            self._dirty = False


    class RandomSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.RandomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.maximum = self._io.read_u1()
            self.minimum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.RandomSelection, self)._write__seq(io)
            self._io.write_u1(self.maximum)
            self._io.write_u1(self.minimum)


        def _check(self):
            self._dirty = False


    class ReorderPresets(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.ReorderPresets, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_scene_codes = self._io.read_u1()
            self.scene_codes = []
            for i in range(self.num_scene_codes):
                self.scene_codes.append(self._io.read_u2le())

            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.scene_codes)):
                pass



        def _write__seq(self, io=None):
            super(H60b0.ReorderPresets, self)._write__seq(io)
            self._io.write_u1(self.num_scene_codes)
            for i in range(len(self.scene_codes)):
                pass
                self._io.write_u2le(self.scene_codes[i])

            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.scene_codes) != self.num_scene_codes:
                raise kaitaistruct.ConsistencyError(u"scene_codes", self.num_scene_codes, len(self.scene_codes))
            for i in range(len(self.scene_codes)):
                pass

            self._dirty = False


    class Report(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Report, self).__init__(_io)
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
                self.body = H60b0.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.SourceReport(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupReport(_io__raw_body, self, self._root)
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
            super(H60b0.Report, self)._write__seq(io)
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


    class Ripple(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Ripple, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.flow_speed = self._io.read_u1()
            if not self.flow_speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.flow_speed, self._io, u"/types/ripple/seq/0")
            self.direction = self._io.read_bytes(1)
            if not self.direction == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.direction, self._io, u"/types/ripple/seq/1")
            self.enabled = self._io.read_u1()
            if not  ((self.enabled == 0) or (self.enabled == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.enabled, self._io, u"/types/ripple/seq/2")
            if self.enabled == 1:
                pass
                self.family = self._io.read_bytes(1)
                if not self.family == b"\x02":
                    raise kaitaistruct.ValidationNotEqualError(b"\x02", self.family, self._io, u"/types/ripple/seq/3")

            if self.enabled == 1:
                pass
                self.fade = H60b0.Palette(self._io, self, self._root)
                self.fade._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.enabled == 1:
                pass

            if self.enabled == 1:
                pass
                self.fade._fetch_instances()



        def _write__seq(self, io=None):
            super(H60b0.Ripple, self)._write__seq(io)
            self._io.write_u1(self.flow_speed)
            self._io.write_bytes(self.direction)
            self._io.write_u1(self.enabled)
            if self.enabled == 1:
                pass
                self._io.write_bytes(self.family)

            if self.enabled == 1:
                pass
                self.fade._write__seq(self._io)



        def _check(self):
            if not self.flow_speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.flow_speed, None, u"/types/ripple/seq/0")
            if len(self.direction) != 1:
                raise kaitaistruct.ConsistencyError(u"direction", 1, len(self.direction))
            if not self.direction == b"\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01", self.direction, None, u"/types/ripple/seq/1")
            if not  ((self.enabled == 0) or (self.enabled == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.enabled, None, u"/types/ripple/seq/2")
            if self.enabled == 1:
                pass
                if len(self.family) != 1:
                    raise kaitaistruct.ConsistencyError(u"family", 1, len(self.family))
                if not self.family == b"\x02":
                    raise kaitaistruct.ValidationNotEqualError(b"\x02", self.family, None, u"/types/ripple/seq/3")

            if self.enabled == 1:
                pass
                if self.fade._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"fade", self._root, self.fade._root)
                if self.fade._parent != self:
                    raise kaitaistruct.ConsistencyError(u"fade", self, self.fade._parent)

            self._dirty = False


    class RippleParameters(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.RippleParameters, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.effect = self._io.read_u1()
            self.duration = self._io.read_u2be()
            self.movement_speed = self._io.read_u1()
            self.movement = self._io.read_u1()
            self.colour_mode = self._io.read_u1()
            self.colour_speed = self._io.read_u1()
            self.suffix = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.RippleParameters, self)._write__seq(io)
            self._io.write_u1(self.effect)
            self._io.write_u2be(self.duration)
            self._io.write_u1(self.movement_speed)
            self._io.write_u1(self.movement)
            self._io.write_u1(self.colour_mode)
            self._io.write_u1(self.colour_speed)
            self._io.write_bytes(self.suffix)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"suffix", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class RippleRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.RippleRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H60b0.RippleParameters(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.RippleRecord, self)._write__seq(io)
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


    class RippleSection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.RippleSection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = H60b0.RippleRecord(self._io, self, self._root)
                try:
                    _t_records._read()
                finally:
                    self.records.append(_t_records)

            self.suffix = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.records)):
                pass
                self.records[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H60b0.RippleSection, self)._write__seq(io)
            self._io.write_u1(self.num_records)
            for i in range(len(self.records)):
                pass
                self.records[i]._write__seq(self._io)

            self._io.write_bytes(self.suffix)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"suffix", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.records) != self.num_records:
                raise kaitaistruct.ConsistencyError(u"records", self.num_records, len(self.records))
            for i in range(len(self.records)):
                pass
                if self.records[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"records", self._root, self.records[i]._root)
                if self.records[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"records", self, self.records[i]._parent)

            self._dirty = False


    class RippleUpload(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.RippleUpload, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_side = self._io.read_u2be()
            self._raw_side = self._io.read_bytes(self.len_side)
            _io__raw_side = KaitaiStream(BytesIO(self._raw_side))
            self.side = H60b0.LayeredEffect(_io__raw_side, self, self._root)
            self.side._read()
            self.len_top = self._io.read_u2be()
            self._raw_top = self._io.read_bytes(self.len_top)
            _io__raw_top = KaitaiStream(BytesIO(self._raw_top))
            self.top = H60b0.RippleSection(_io__raw_top, self, self._root)
            self.top._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/ripple_upload/seq/4")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.side._fetch_instances()
            self.top._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H60b0.RippleUpload, self)._write__seq(io)
            self._io.write_u2be(self.len_side)
            _io__raw_side = KaitaiStream(BytesIO(bytearray(self.len_side)))
            self._io.add_child_stream(_io__raw_side)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_side))
            def handler(parent, _io__raw_side=_io__raw_side):
                self._raw_side = _io__raw_side.to_byte_array()
                if len(self._raw_side) != self.len_side:
                    raise kaitaistruct.ConsistencyError(u"raw(side)", self.len_side, len(self._raw_side))
                parent.write_bytes(self._raw_side)
            _io__raw_side.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.side._write__seq(_io__raw_side)
            self._io.write_u2be(self.len_top)
            _io__raw_top = KaitaiStream(BytesIO(bytearray(self.len_top)))
            self._io.add_child_stream(_io__raw_top)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_top))
            def handler(parent, _io__raw_top=_io__raw_top):
                self._raw_top = _io__raw_top.to_byte_array()
                if len(self._raw_top) != self.len_top:
                    raise kaitaistruct.ConsistencyError(u"raw(top)", self.len_top, len(self._raw_top))
                parent.write_bytes(self._raw_top)
            _io__raw_top.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.top._write__seq(_io__raw_top)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.side._root != self._root:
                raise kaitaistruct.ConsistencyError(u"side", self._root, self.side._root)
            if self.side._parent != self:
                raise kaitaistruct.ConsistencyError(u"side", self, self.side._parent)
            if self.top._root != self._root:
                raise kaitaistruct.ConsistencyError(u"top", self._root, self.top._root)
            if self.top._parent != self:
                raise kaitaistruct.ConsistencyError(u"top", self, self.top._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/ripple_upload/seq/4")

            self._dirty = False


    class SceneReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.SceneReply, self)._write__seq(io)
            self._io.write_u2le(self.scene_id)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SceneWithMusic(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SceneWithMusic, self).__init__(_io)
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
            super(H60b0.SceneWithMusic, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self._io.write_u2le(self.music_code)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Sections(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Sections, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.length_high = self._io.read_bytes(1)
            if not self.length_high == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.length_high, self._io, u"/types/sections/seq/0")
            self.len_top = self._io.read_u1()
            self._raw_top = self._io.read_bytes(self.len_top)
            _io__raw_top = KaitaiStream(BytesIO(self._raw_top))
            self.top = H60b0.Ripple(_io__raw_top, self, self._root)
            self.top._read()
            _ = self.top
            if not self.len_top == (6 + _.fade.num_colours * 3 if _.enabled == 1 else 3):
                raise kaitaistruct.ValidationExprError(self.top, self._io, u"/types/sections/seq/2")
            self.len_side = self._io.read_u1()
            _ = self.len_side
            if not self._parent.layout == (self.len_top + _) + 4:
                raise kaitaistruct.ValidationExprError(self.len_side, self._io, u"/types/sections/seq/3")
            self._raw_side = self._io.read_bytes(self.len_side)
            _io__raw_side = KaitaiStream(BytesIO(self._raw_side))
            self.side = H60b0.SideZone(_io__raw_side, self, self._root)
            self.side._read()
            _ = self.side
            if not  ((_.family == 2 - self.top.enabled) and (self.len_side == (1 if self.top.enabled == 1 else 3 + _.fade.num_colours * 3))) :
                raise kaitaistruct.ValidationExprError(self.side, self._io, u"/types/sections/seq/4")
            self.bottom_disabled = self._io.read_bytes(2)
            if not self.bottom_disabled == b"\x01\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01\x01", self.bottom_disabled, self._io, u"/types/sections/seq/5")
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.top._fetch_instances()
            self.side._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.Sections, self)._write__seq(io)
            self._io.write_bytes(self.length_high)
            self._io.write_u1(self.len_top)
            _io__raw_top = KaitaiStream(BytesIO(bytearray(self.len_top)))
            self._io.add_child_stream(_io__raw_top)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_top))
            def handler(parent, _io__raw_top=_io__raw_top):
                self._raw_top = _io__raw_top.to_byte_array()
                if len(self._raw_top) != self.len_top:
                    raise kaitaistruct.ConsistencyError(u"raw(top)", self.len_top, len(self._raw_top))
                parent.write_bytes(self._raw_top)
            _io__raw_top.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.top._write__seq(_io__raw_top)
            self._io.write_u1(self.len_side)
            _io__raw_side = KaitaiStream(BytesIO(bytearray(self.len_side)))
            self._io.add_child_stream(_io__raw_side)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (self.len_side))
            def handler(parent, _io__raw_side=_io__raw_side):
                self._raw_side = _io__raw_side.to_byte_array()
                if len(self._raw_side) != self.len_side:
                    raise kaitaistruct.ConsistencyError(u"raw(side)", self.len_side, len(self._raw_side))
                parent.write_bytes(self._raw_side)
            _io__raw_side.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.side._write__seq(_io__raw_side)
            self._io.write_bytes(self.bottom_disabled)


        def _check(self):
            if len(self.length_high) != 1:
                raise kaitaistruct.ConsistencyError(u"length_high", 1, len(self.length_high))
            if not self.length_high == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.length_high, None, u"/types/sections/seq/0")
            if self.top._root != self._root:
                raise kaitaistruct.ConsistencyError(u"top", self._root, self.top._root)
            if self.top._parent != self:
                raise kaitaistruct.ConsistencyError(u"top", self, self.top._parent)
            _ = self.top
            if not self.len_top == (6 + _.fade.num_colours * 3 if _.enabled == 1 else 3):
                raise kaitaistruct.ValidationExprError(self.top, None, u"/types/sections/seq/2")
            _ = self.len_side
            if not self._parent.layout == (self.len_top + _) + 4:
                raise kaitaistruct.ValidationExprError(self.len_side, None, u"/types/sections/seq/3")
            if self.side._root != self._root:
                raise kaitaistruct.ConsistencyError(u"side", self._root, self.side._root)
            if self.side._parent != self:
                raise kaitaistruct.ConsistencyError(u"side", self, self.side._parent)
            _ = self.side
            if not  ((_.family == 2 - self.top.enabled) and (self.len_side == (1 if self.top.enabled == 1 else 3 + _.fade.num_colours * 3))) :
                raise kaitaistruct.ValidationExprError(self.side, None, u"/types/sections/seq/4")
            if len(self.bottom_disabled) != 2:
                raise kaitaistruct.ConsistencyError(u"bottom_disabled", 2, len(self.bottom_disabled))
            if not self.bottom_disabled == b"\x01\x01":
                raise kaitaistruct.ValidationNotEqualError(b"\x01\x01", self.bottom_disabled, None, u"/types/sections/seq/5")
            self._dirty = False


    class SegmentPageReply(ReadWriteKaitaiStruct):
        """Brightness and colour by segment. A page can have more slots than segments;
        the unused bytes are kept but never read as segments.
        """
        def __init__(self, segment_count, group_size, _io=None, _parent=None, _root=None):
            super(H60b0.SegmentPageReply, self).__init__(_io)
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
                _t_segments = H60b0.SegmentRecordReply(self._io, self, self._root)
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
            super(H60b0.SegmentPageReply, self)._write__seq(io)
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
            super(H60b0.SegmentQueryBody, self).__init__(_io)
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
            super(H60b0.SegmentQueryBody, self)._write__seq(io)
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
            super(H60b0.SegmentRecordReply, self).__init__(_io)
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
            super(H60b0.SegmentRecordReply, self)._write__seq(io)
            self._io.write_u1(self.brightness)
            self.colour._write__seq(self._io)


        def _check(self):
            self._dirty = False


    class Setting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Setting, self).__init__(_io)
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
            super(H60b0.Setting, self)._write__seq(io)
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


    class Side(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Side, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H60b0.SideMode, self._io.read_u1())
            if not isinstance(self.mode, H60b0.SideMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/side/seq/0")
            self.body = H60b0.SidePalette(self.mode, False, self._io, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.Side, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self.body._write__seq(self._io)


        def _check(self):
            if not isinstance(self.mode, H60b0.SideMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/side/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            if self.body.mode != self.mode:
                raise kaitaistruct.ConsistencyError(u"body", self.mode, self.body.mode)
            if self.body.paired != False:
                raise kaitaistruct.ConsistencyError(u"body", False, self.body.paired)
            self._dirty = False


    class SidePair(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SidePair, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H60b0.SideMode, self._io.read_u1())
            if not self.mode == H60b0.SideMode.combined:
                raise kaitaistruct.ValidationNotEqualError(H60b0.SideMode.combined, self.mode, self._io, u"/types/side_pair/seq/0")
            self.top = H60b0.SidePart(self._io, self, self._root)
            self.top._read()
            self.side = H60b0.SidePart(self._io, self, self._root)
            self.side._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/side_pair/seq/3")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            self.top._fetch_instances()
            self.side._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H60b0.SidePair, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            self.top._write__seq(self._io)
            self.side._write__seq(self._io)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.mode == H60b0.SideMode.combined:
                raise kaitaistruct.ValidationNotEqualError(H60b0.SideMode.combined, self.mode, None, u"/types/side_pair/seq/0")
            if self.top._root != self._root:
                raise kaitaistruct.ConsistencyError(u"top", self._root, self.top._root)
            if self.top._parent != self:
                raise kaitaistruct.ConsistencyError(u"top", self, self.top._parent)
            if self.side._root != self._root:
                raise kaitaistruct.ConsistencyError(u"side", self._root, self.side._root)
            if self.side._parent != self:
                raise kaitaistruct.ConsistencyError(u"side", self, self.side._parent)
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/side_pair/seq/3")

            self._dirty = False


    class SidePalette(ReadWriteKaitaiStruct):
        def __init__(self, mode, paired, _io=None, _parent=None, _root=None):
            super(H60b0.SidePalette, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.mode = mode
            self.paired = paired

        def _read(self):
            self.num_palette = self._io.read_u1()
            _ = self.num_palette
            if not  ((self.mode != H60b0.SideMode.combined) and (_ >= 1) and (_ <= 8)) :
                raise kaitaistruct.ValidationExprError(self.num_palette, self._io, u"/types/side_palette/seq/0")
            self.palette = []
            for i in range(self.num_palette):
                _t_palette = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_palette._read()
                finally:
                    self.palette.append(_t_palette)

            _on = self.mode
            if _on == H60b0.SideMode.bloom:
                pass
                self.tail = H60b0.Style(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.flowing_light:
                pass
                self.tail = H60b0.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.hopping:
                pass
                self.tail = H60b0.HoppingRange(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.luminous:
                pass
                self.tail = H60b0.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.none:
                pass
                self.tail = H60b0.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.rhythm:
                pass
                self.tail = H60b0.SideRhythm(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.shiny:
                pass
                self.tail = H60b0.Style(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.stippling:
                pass
                self.tail = H60b0.Empty(self._io, self, self._root)
                self.tail._read()
            elif _on == H60b0.SideMode.whirlwind:
                pass
                self.tail = H60b0.Empty(self._io, self, self._root)
                self.tail._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                _ = self.padding[i]
                if not  (((not (self.paired))) and (_ == 0)) :
                    raise kaitaistruct.ValidationExprError(self.padding[i], self._io, u"/types/side_palette/seq/3")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.palette)):
                pass
                self.palette[i]._fetch_instances()

            _on = self.mode
            if _on == H60b0.SideMode.bloom:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.flowing_light:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.hopping:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.luminous:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.none:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.rhythm:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.shiny:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.stippling:
                pass
                self.tail._fetch_instances()
            elif _on == H60b0.SideMode.whirlwind:
                pass
                self.tail._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H60b0.SidePalette, self)._write__seq(io)
            self._io.write_u1(self.num_palette)
            for i in range(len(self.palette)):
                pass
                self.palette[i]._write__seq(self._io)

            _on = self.mode
            if _on == H60b0.SideMode.bloom:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.flowing_light:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.hopping:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.luminous:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.none:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.rhythm:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.shiny:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.stippling:
                pass
                self.tail._write__seq(self._io)
            elif _on == H60b0.SideMode.whirlwind:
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
            _ = self.num_palette
            if not  ((self.mode != H60b0.SideMode.combined) and (_ >= 1) and (_ <= 8)) :
                raise kaitaistruct.ValidationExprError(self.num_palette, None, u"/types/side_palette/seq/0")
            if len(self.palette) != self.num_palette:
                raise kaitaistruct.ConsistencyError(u"palette", self.num_palette, len(self.palette))
            for i in range(len(self.palette)):
                pass

            _on = self.mode
            if _on == H60b0.SideMode.bloom:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.flowing_light:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.hopping:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.luminous:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.none:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.rhythm:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.shiny:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.stippling:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            elif _on == H60b0.SideMode.whirlwind:
                pass
                if self.tail._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"tail", self._root, self.tail._root)
                if self.tail._parent != self:
                    raise kaitaistruct.ConsistencyError(u"tail", self, self.tail._parent)
            for i in range(len(self.padding)):
                pass
                _ = self.padding[i]
                if not  (((not (self.paired))) and (_ == 0)) :
                    raise kaitaistruct.ValidationExprError(self.padding[i], None, u"/types/side_palette/seq/3")

            self._dirty = False


    class SidePart(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SidePart, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H60b0.SideMode, self._io.read_u1())
            if not isinstance(self.mode, H60b0.SideMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, self._io, u"/types/side_part/seq/0")
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H60b0.SidePalette(self.mode, True, _io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.SidePart, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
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
            if not isinstance(self.mode, H60b0.SideMode):
                raise kaitaistruct.ValidationNotInEnumError(self.mode, None, u"/types/side_part/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            if self.body.mode != self.mode:
                raise kaitaistruct.ConsistencyError(u"body", self.mode, self.body.mode)
            if self.body.paired != True:
                raise kaitaistruct.ConsistencyError(u"body", True, self.body.paired)
            self._dirty = False


    class SideRhythm(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SideRhythm, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.gradient = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.SideRhythm, self)._write__seq(io)
            self._io.write_u1(self.gradient)


        def _check(self):
            self._dirty = False


    class SideZone(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SideZone, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = self._io.read_u1()
            if not  ((self.family == 1) or (self.family == 2)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.family, self._io, u"/types/side_zone/seq/0")
            if self.family == 2:
                pass
                self.fade = H60b0.Palette(self._io, self, self._root)
                self.fade._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.family == 2:
                pass
                self.fade._fetch_instances()



        def _write__seq(self, io=None):
            super(H60b0.SideZone, self)._write__seq(io)
            self._io.write_u1(self.family)
            if self.family == 2:
                pass
                self.fade._write__seq(self._io)



        def _check(self):
            if not  ((self.family == 1) or (self.family == 2)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.family, None, u"/types/side_zone/seq/0")
            if self.family == 2:
                pass
                if self.fade._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"fade", self._root, self.fade._root)
                if self.fade._parent != self:
                    raise kaitaistruct.ConsistencyError(u"fade", self, self.fade._parent)

            self._dirty = False


    class SourceFadeBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SourceFadeBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.layout = self._io.read_u1()
            _on = self.layout
            if _on == 1:
                pass
                self.body = H60b0.Whole(self._io, self, self._root)
                self.body._read()
            elif _on == 13:
                pass
                self.body = H60b0.Advanced(self._io, self, self._root)
                self.body._read()
            else:
                pass
                self.body = H60b0.Sections(self._io, self, self._root)
                self.body._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/source_fade_body/seq/2")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.layout
            if _on == 1:
                pass
                self.body._fetch_instances()
            elif _on == 13:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H60b0.SourceFadeBody, self)._write__seq(io)
            self._io.write_u1(self.layout)
            _on = self.layout
            if _on == 1:
                pass
                self.body._write__seq(self._io)
            elif _on == 13:
                pass
                self.body._write__seq(self._io)
            else:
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
            _on = self.layout
            if _on == 1:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == 13:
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
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/source_fade_body/seq/2")

            self._dirty = False


    class SourceModeReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SourceModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            if self._io.size() >= 6:
                pass
                self.appearance = H60b0.Appearance(self._io, self, self._root)
                self.appearance._read()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self._io.size() >= 6:
                pass
                self.appearance._fetch_instances()



        def _write__seq(self, io=None):
            super(H60b0.SourceModeReply, self)._write__seq(io)
            if self._io.size() >= 6:
                pass
                if self.appearance._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"appearance", self._root, self.appearance._root)
                if self.appearance._parent != self:
                    raise kaitaistruct.ConsistencyError(u"appearance", self, self.appearance._parent)
                self.appearance._write__seq(self._io)

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SourceReport(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SourceReport, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.prefix = self._io.read_u1()
            self.switches = H60b0.Flags(self._io, self, self._root)
            self.switches._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.switches._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.SourceReport, self)._write__seq(io)
            self._io.write_u1(self.prefix)
            self.switches._write__seq(self._io)


        def _check(self):
            if self.switches._root != self._root:
                raise kaitaistruct.ConsistencyError(u"switches", self._root, self.switches._root)
            if self.switches._parent != self:
                raise kaitaistruct.ConsistencyError(u"switches", self, self.switches._parent)
            self._dirty = False


    class SourceWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.SourceWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = self._io.read_bytes(3)
            if not self.header == b"\x33\x05\x2C":
                raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x2C", self.header, self._io, u"/types/source_write/seq/0")
            self._raw_body = self._io.read_bytes(16)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H60b0.Command(_io__raw_body, self, self._root)
            self.body._read()
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.SourceWrite, self)._write__seq(io)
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
            if not self.header == b"\x33\x05\x2C":
                raise kaitaistruct.ValidationNotEqualError(b"\x33\x05\x2C", self.header, None, u"/types/source_write/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class StatusQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.source_parts) or (self.domain == standard_queries.StandardQueries.Domain.power_on_behaviour) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module) or (self.domain == standard_queries.StandardQueries.Domain.preset_count) or (self.domain == standard_queries.StandardQueries.Domain.preset_colours) or (self.domain == standard_queries.StandardQueries.Domain.preset_scenes)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.preset_colours:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PresetPageQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.preset_scenes:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PresetPageQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.SegmentQueryBody(3, _io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.preset_colours:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.preset_scenes:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.StatusQuery, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.dreamview_module:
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
            elif _on == standard_queries.StandardQueries.Domain.preset_colours:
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
            elif _on == standard_queries.StandardQueries.Domain.preset_scenes:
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
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.source_parts) or (self.domain == standard_queries.StandardQueries.Domain.power_on_behaviour) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module) or (self.domain == standard_queries.StandardQueries.Domain.preset_count) or (self.domain == standard_queries.StandardQueries.Domain.preset_colours) or (self.domain == standard_queries.StandardQueries.Domain.preset_scenes)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.preset_colours:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_queries.StandardQueries.Domain.preset_scenes:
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
                if self.body.group_count != 3:
                    raise kaitaistruct.ConsistencyError(u"body", 3, self.body.group_count)
            else:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class StatusReply(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H60b0.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.source_parts) or (self.domain == standard_status.StandardStatus.Domain.power_on_behaviour) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module) or (self.domain == standard_status.StandardStatus.Domain.preset_count) or (self.domain == standard_status.StandardStatus.Domain.preset_colours) or (self.domain == standard_status.StandardStatus.Domain.preset_scenes)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.ColourMode(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicGroupReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PowerOnReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.preset_colours:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PresetColoursReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.preset_count:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PresetCountReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.preset_scenes:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PresetScenesReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.SegmentPageReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.source_parts:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.Detail(_io__raw_body, self, self._root)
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
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.power_on_behaviour:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.preset_colours:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.preset_count:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.preset_scenes:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.source_parts:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H60b0.StatusReply, self)._write__seq(io)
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
            elif _on == standard_status.StandardStatus.Domain.preset_colours:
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
            elif _on == standard_status.StandardStatus.Domain.preset_count:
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
            elif _on == standard_status.StandardStatus.Domain.preset_scenes:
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
            elif _on == standard_status.StandardStatus.Domain.source_parts:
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
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.source_parts) or (self.domain == standard_status.StandardStatus.Domain.power_on_behaviour) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module) or (self.domain == standard_status.StandardStatus.Domain.preset_count) or (self.domain == standard_status.StandardStatus.Domain.preset_colours) or (self.domain == standard_status.StandardStatus.Domain.preset_scenes)) :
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
            elif _on == standard_status.StandardStatus.Domain.preset_colours:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.preset_count:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == standard_status.StandardStatus.Domain.preset_scenes:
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
            elif _on == standard_status.StandardStatus.Domain.source_parts:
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


    class Style(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Style, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.style = KaitaiStream.resolve_enum(H60b0.MusicStyle, self._io.read_u1())
            if not isinstance(self.style, H60b0.MusicStyle):
                raise kaitaistruct.ValidationNotInEnumError(self.style, self._io, u"/types/style/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.Style, self)._write__seq(io)
            self._io.write_u1(int(self.style))


        def _check(self):
            if not isinstance(self.style, H60b0.MusicStyle):
                raise kaitaistruct.ValidationNotInEnumError(self.style, None, u"/types/style/seq/0")
            self._dirty = False


    class UnknownSelection(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.UnknownSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.parameters = self._io.read_bytes(2)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H60b0.UnknownSelection, self)._write__seq(io)
            self._io.write_bytes(self.parameters)


        def _check(self):
            if len(self.parameters) != 2:
                raise kaitaistruct.ConsistencyError(u"parameters", 2, len(self.parameters))
            self._dirty = False


    class UploadAck(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.UploadAck, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = self._io.read_u1()
            if not  ((self.opcode == 11) or (self.opcode == 65) or (self.opcode == 88) or (self.opcode == 90)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, self._io, u"/types/upload_ack/seq/0")
            if self.opcode == 65:
                pass
                self.prefix = self._io.read_u1()

            self.status = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.opcode == 65:
                pass



        def _write__seq(self, io=None):
            super(H60b0.UploadAck, self)._write__seq(io)
            self._io.write_u1(self.opcode)
            if self.opcode == 65:
                pass
                self._io.write_u1(self.prefix)

            self._io.write_u1(self.status)


        def _check(self):
            if not  ((self.opcode == 11) or (self.opcode == 65) or (self.opcode == 88) or (self.opcode == 90)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, None, u"/types/upload_ack/seq/0")
            if self.opcode == 65:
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
            super(H60b0.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.lamp_presets) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.ripple_scene) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.lamp_presets:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.PresetEdit(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.MusicBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.native_layers:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.SourceFadeBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.ripple_scene:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.RippleUpload(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.ripple_scene:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H60b0.UploadBody, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_u1(int(self.subtype))
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.lamp_presets:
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.ripple_scene:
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
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.lamp_presets) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.ripple_scene) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.native_layers)) :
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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.ripple_scene:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class VersionTripletReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.VersionTripletReply, self).__init__(_io)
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
            super(H60b0.VersionTripletReply, self)._write__seq(io)
            self._io.write_s1(self.major)
            self._io.write_s1(self.minor)
            self._io.write_s1(self.patch)


        def _check(self):
            self._dirty = False


    class Whole(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Whole, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.variant = self._io.read_bytes(1)
            if not self.variant == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.variant, self._io, u"/types/whole/seq/0")
            self.fade = H60b0.Palette(self._io, self, self._root)
            self.fade._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.fade._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.Whole, self)._write__seq(io)
            self._io.write_bytes(self.variant)
            self.fade._write__seq(self._io)


        def _check(self):
            if len(self.variant) != 1:
                raise kaitaistruct.ConsistencyError(u"variant", 1, len(self.variant))
            if not self.variant == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.variant, None, u"/types/whole/seq/0")
            if self.fade._root != self._root:
                raise kaitaistruct.ConsistencyError(u"fade", self._root, self.fade._root)
            if self.fade._parent != self:
                raise kaitaistruct.ConsistencyError(u"fade", self, self.fade._parent)
            self._dirty = False


    class WifiInfoReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.WifiInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mac = self._io.read_bytes(6)
            self.firmware = H60b0.VersionTripletReply(self._io, self, self._root)
            self.firmware._read()
            self.hardware = H60b0.VersionTripletReply(self._io, self, self._root)
            self.hardware._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.firmware._fetch_instances()
            self.hardware._fetch_instances()


        def _write__seq(self, io=None):
            super(H60b0.WifiInfoReply, self)._write__seq(io)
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


    class Write(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H60b0.Write, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/write/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.CombinedQuery(_io__raw_body, self, self._root)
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
                self.body = H60b0.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H60b0.StatusQuery(_io__raw_body, self, self._root)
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
            super(H60b0.Write, self)._write__seq(io)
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
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.bulk)) :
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
            super(H60b0.ZeroBody, self).__init__(_io)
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
            super(H60b0.ZeroBody, self)._write__seq(io)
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




H60b0.CombinedQuery.command = b'\x03\x04'
H60b0.CombinedQuery.domains = b'A\xa5B,'
H60b0.Colour.unknown_tail = bytes(8)
H60b0.Setting.unknown_tail = bytes(15)
H60b0.Whole.variant = b'\x00'
H60b0.Advanced.top_disabled = b'\x00\x00'
H60b0.Advanced.side_family = b'\x01'
H60b0.Sections.length_high = b'\x00'
H60b0.Sections.bottom_disabled = b'\x01\x01'
H60b0.Ripple.direction = b'\x01'
H60b0.Ripple.fixed_family = b'\x02'
H60b0.FirstFrameReply.command = b'\x03'
H60b0.FirstFrameReply.discriminator = b'\x00'
H60b0.SourceWrite.header = b'3\x05,'

H60b0.SideMode.single = H60b0.Side
H60b0.SideMode.pair = H60b0.SidePair
H60b0.SideMode.part = H60b0.SidePart
H60b0.SideMode.targets = ('top', 'side')

H60b0.SideMode.body = H60b0.SidePalette
H60b0.SidePalette.layouts = {
    H60b0.SideMode.stippling: (H60b0.Empty, {}, 0),
    H60b0.SideMode.bloom: (H60b0.Style, {'style': H60b0.MusicStyle}, 1),
    H60b0.SideMode.shiny: (H60b0.Style, {'style': H60b0.MusicStyle}, 1),
    H60b0.SideMode.rhythm: (H60b0.SideRhythm, {'gradient': int}, 1),
    H60b0.SideMode.flowing_light: (H60b0.Empty, {}, 0),
    H60b0.SideMode.whirlwind: (H60b0.Empty, {}, 0),
    H60b0.SideMode.none: (H60b0.Empty, {}, 0),
    H60b0.SideMode.luminous: (H60b0.Empty, {}, 0),
    H60b0.SideMode.hopping: (H60b0.HoppingRange, {'base_colour': tuple, 'relative_brightness': int, 'speed': int, 'length_min': int, 'length_max': int, 'count_min': int, 'count_max': int}, 6 + 1 * shared_values.SharedValues().rgb_size),
}
