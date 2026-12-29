# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO
from . import bulk_status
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


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H6076(KaitaiStruct):
    """A slim floor lamp that casts multicoloured light onto a wall."""
    def __init__(self, _io, _parent=None, _root=None):
        super(H6076, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass


    def _fetch_instances(self):
        pass

    class AckReply(KaitaiStruct):
        def __init__(self, protocol, _io, _parent=None, _root=None):
            super(H6076.AckReply, self).__init__(_io)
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


        def _fetch_instances(self):
            pass
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass

            if  ((self.protocol == int(framing.Framing.Prefix.command)) and (self.opcode == int(standard_commands.StandardCommands.CommandOp.dreamview_module))) :
                pass


        @property
        def is_success(self):
            if hasattr(self, '_m_is_success'):
                return self._m_is_success

            self._m_is_success = self.status == 0
            return getattr(self, '_m_is_success', None)

        @property
        def is_upload(self):
            if hasattr(self, '_m_is_upload'):
                return self._m_is_upload

            self._m_is_upload = self.protocol == int(framing.Framing.Prefix.byte_index_upload)
            return getattr(self, '_m_is_upload', None)

        @property
        def template_status(self):
            """Absolute byte 3 when byte 2 is a template upload prefix."""
            if hasattr(self, '_m_template_status'):
                return self._m_template_status

            if  ((self.is_upload) and (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.layered_effect))) :
                pass
                self._m_template_status = KaitaiStream.byte_array_index(self.unknown_tail, 0)

            return getattr(self, '_m_template_status', None)

        @property
        def template_success(self):
            if hasattr(self, '_m_template_success'):
                return self._m_template_success

            if  ((self.is_upload) and (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.layered_effect))) :
                pass
                self._m_template_success = self.template_status == 0

            return getattr(self, '_m_template_success', None)


    class AppliedArea(KaitaiStruct):
        """Width 0 is the canonical encoding for width 10; 0x00 and 0xa0 are therefore both full width at index 0 but stay byte-distinct and must round-trip unchanged.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.AppliedArea, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.width_tenths = self._io.read_bits_int_be(4)
            self.start_tenths = self._io.read_bits_int_be(4)


        def _fetch_instances(self):
            pass


    class BloomTail(KaitaiStruct):
        """Bloom tail; explicit styles set both speeds. Variable no-rhythm speed is reconstructed."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BloomTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.no_rhythm_speed = self._io.read_u1()
            self.rhythm_speed = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class BrightnessBlock(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BrightnessBlock, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scope_start = self._io.read_u1()
            self.scope_end = self._io.read_u1()
            self.order = KaitaiStream.resolve_enum(shared_values.SharedValues.BrightnessOrder, self._io.read_u1())
            self.speed = self._io.read_u1()
            self.brightest_retention = self._io.read_u1()
            self.darkest_retention = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class BrightnessCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BrightnessCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, self._io, u"/types/brightness_cmd/seq/0")


        def _fetch_instances(self):
            pass


    class BrightnessReply(KaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class BulkPayload(KaitaiStruct):
        def __init__(self, segment_count, group_size, _io, _parent=None, _root=None):
            super(H6076.BulkPayload, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.group_size = group_size

        def _read(self):
            self.records = []
            i = 0
            while not self._io.is_eof():
                _t_records = H6076.BulkStatusRecordReply(self.segment_count, self.group_size, self._io, self, self._root)
                try:
                    _t_records._read()
                finally:
                    self.records.append(_t_records)
                _ = self.records[i]
                if not  ((_.domain != bulk_status.BulkStatus.Domain.segments) or (_.length >= 1 + self.group_size * 4)) :
                    raise kaitaistruct.ValidationExprError(self.records[i], self._io, u"/types/bulk_payload/seq/0")
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.records)):
                pass
                self.records[i]._fetch_instances()



    class BulkQuery(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BulkQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.command = self._io.read_bytes(1)
            if not self.command == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.command, self._io, u"/types/bulk_query/seq/0")
            self.num_domains = self._io.read_u1()
            if not self.num_domains <= 16:
                raise kaitaistruct.ValidationGreaterThanError(16, self.num_domains, self._io, u"/types/bulk_query/seq/1")
            self.domains = []
            for i in range(self.num_domains):
                self.domains.append(self._io.read_u1())
                if not  ((self.domains[i] == 165) or (self.domains[i] == 163)) :
                    raise kaitaistruct.ValidationNotAnyOfError(self.domains[i], self._io, u"/types/bulk_query/seq/2")

            self.padding = self._io.read_bytes(16 - self.num_domains)


        def _fetch_instances(self):
            pass
            for i in range(len(self.domains)):
                pass



    class BulkStatusBrightnessReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BulkStatusBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class BulkStatusFlagReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BulkStatusFlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class BulkStatusFrameReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BulkStatusFrameReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u1()
            _on = self.index
            if _on == 0:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.FirstFrameReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)


        def _fetch_instances(self):
            pass
            _on = self.index
            if _on == 0:
                pass
                self.body._fetch_instances()
            else:
                pass


    class BulkStatusPowerReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BulkStatusPowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class BulkStatusRecordReply(KaitaiStruct):
        def __init__(self, segment_count, group_size, _io, _parent=None, _root=None):
            super(H6076.BulkStatusRecordReply, self).__init__(_io)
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
                self.body = H6076.BulkStatusBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.ModeReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.BulkStatusFlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.parts:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.PartsReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.BulkStatusPowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.power_on_behaviour:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.PowerOnReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == bulk_status.BulkStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(self.length)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.SegmentsReply(self.segment_count, self.group_size, _io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(self.length)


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
            elif _on == bulk_status.BulkStatus.Domain.parts:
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


    class BulkStatusStaticReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.BulkStatusStaticReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.gradual = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class ColourModeQueryBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.ColourModeQueryBody, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



    class ColourModeReply(KaitaiStruct):
        """The modes this lamp reports. Any other mode is left opaque."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.ColourModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(standard_status.StandardStatus.ColourMode, self._io.read_u1())
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.big_endian_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.StaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.FloorMusicReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.ExternalMusic(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.rhythm_flag_music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.FloorMusicReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.StaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes(16)


        def _fetch_instances(self):
            pass
            _on = self.mode
            if _on == standard_status.StandardStatus.ColourMode.big_endian_static:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.music_indicator:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.rhythm_flag_music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


    class CombinedDiy(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.CombinedDiy, self).__init__(_io)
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
            self.palette = H6076.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.seqlen = self._io.read_u1()
            _ = self.seqlen
            if not _ % 2 == 0:
                raise kaitaistruct.ValidationExprError(self.seqlen, self._io, u"/types/combined_diy/seq/4")
            self.pairs = []
            for i in range(self.seqlen // 2):
                _t_pairs = H6076.FamilyVariant(self._io, self, self._root)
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



        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()
            for i in range(len(self.pairs)):
                pass
                self.pairs[i]._fetch_instances()

            for i in range(len(self.padding)):
                pass



    class CommandWrite(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(standard_commands.StandardCommands.CommandOp, self._io.read_u1())
            if not  ((self.opcode == standard_commands.StandardCommands.CommandOp.power) or (self.opcode == standard_commands.StandardCommands.CommandOp.brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.multi) or (self.opcode == standard_commands.StandardCommands.CommandOp.gradual) or (self.opcode == standard_commands.StandardCommands.CommandOp.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.BrightnessCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupCommand(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.FlagCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.PowerCmd(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)


        def _fetch_instances(self):
            pass
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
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
            else:
                pass


    class CustomSelection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.CustomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.piece_ics = self._io.read_u1()
            self.gap_ics = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class DayAndNightTail(KaitaiStruct):
        """Day and Night tail; piece count is not logical segment count."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.DayAndNightTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.piece_count = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.gradient = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class DetailReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.DetailReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_prefix = self._io.read_u1()
            self.switches = H6076.SwitchesReply(self._io, self, self._root)
            self.switches._read()


        def _fetch_instances(self):
            pass
            self.switches._fetch_instances()


    class Distribution(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.Distribution, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.backwards = self._io.read_bits_int_be(1) != 0
            self.unknown_extensions = self._io.read_bits_int_be(3)
            self.method = self._io.read_bits_int_be(4)


        def _fetch_instances(self):
            pass


    class DiyPalette(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.DiyPalette, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



    class DiyReply(KaitaiStruct):
        """The reference reads a signed number. Keep its unsigned wire identity for comparison with outgoing selectors."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.DiyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.signed_code = self._io.read_s2le()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass

        @property
        def code(self):
            if hasattr(self, '_m_code'):
                return self._m_code

            self._m_code = self.signed_code & 65535
            return getattr(self, '_m_code', None)


    class DiySelector(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.DiySelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()


        def _fetch_instances(self):
            pass


    class EffectLayer(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.EffectLayer, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.applied_area = H6076.AppliedArea(self._io, self, self._root)
            self.applied_area._read()
            self.selection = H6076.LayerSelection(self._io, self, self._root)
            self.selection._read()
            self.layer_flags = H6076.LayerFlags(self._io, self, self._root)
            self.layer_flags._read()
            self.num_brightness_blocks = self._io.read_u1()
            self.brightness_blocks = []
            for i in range(self.num_brightness_blocks):
                _t_brightness_blocks = H6076.BrightnessBlock(self._io, self, self._root)
                try:
                    _t_brightness_blocks._read()
                finally:
                    self.brightness_blocks.append(_t_brightness_blocks)

            self.distribution = H6076.Distribution(self._io, self, self._root)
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

            self.selected_area_movement = H6076.Movement(self._io, self, self._root)
            self.selected_area_movement._read()
            self.overall_movement = H6076.Movement(self._io, self, self._root)
            self.overall_movement._read()
            self.priority = self._io.read_u1()
            self.excess = self._io.read_bytes_full()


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

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = ((17 + self.num_brightness_blocks * 6) + self.num_palette * 3) + len(self.excess)
            return getattr(self, '_m_encoded_size', None)


    class EnergeticTail(KaitaiStruct):
        """The fixed colour is truncated to the low byte of its packed RGB value."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.EnergeticTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.fixed_colour = self._io.read_u1()
            self.colour_low_byte = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class ExternalMusic(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.ExternalMusic, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.external_id = self._io.read_u2le()
            self.sensitivity = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class FamilyVariant(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.FamilyVariant, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = self._io.read_u1()
            self.variant = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class FirstFrameReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.FirstFrameReply, self).__init__(_io)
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


        def _fetch_instances(self):
            pass


    class FlagCmd(KaitaiStruct):
        """Boolean register body; byte 0 carries 0 or 1 and the remaining bytes are zero."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.FlagCmd, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



    class FlagReply(KaitaiStruct):
        """Only the first byte is the value."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.FlagReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class FountainTail(KaitaiStruct):
        """Fountain tail: start point, piece length (reconstructed), piece count and speed."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.FountainTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.start_point = self._io.read_u1()
            self.piece_len = self._io.read_u1()
            self.piece_num = self._io.read_u1()
            self.speed = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class HardwareQueryBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.HardwareQueryBody, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



    class HardwareVersionReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.HardwareVersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.prefix = self._io.read_bytes(1)
            if not self.prefix == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.prefix, self._io, u"/types/hardware_version_reply/seq/0")
            self.text_bytes = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class HoppingTail(KaitaiStruct):
        """Hopping tail: background RGB, relative brightness, speed and piece bounds (speed and piece ranges reconstructed)."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.HoppingTail, self).__init__(_io)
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


        def _fetch_instances(self):
            pass
            self.background._fetch_instances()


    class LampReportsBrightnessReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.LampReportsBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class LampReportsReply(KaitaiStruct):
        """What the lamp sends unasked after a change.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.LampReportsReply, self).__init__(_io)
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
                self.body = H6076.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.DetailReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.dreamview:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupReport(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()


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


    class LayerFlags(KaitaiStruct):
        """Brightness algorithm 0..2 and brightness type 0..3; other values are preserved."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.LayerFlags, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.brightness_algorithm = self._io.read_bits_int_be(4)
            self.unknown_type_high = self._io.read_bits_int_be(2)
            self.brightness_gradient = self._io.read_bits_int_be(1) != 0
            self.unknown_type_low = self._io.read_bits_int_be(1) != 0


        def _fetch_instances(self):
            pass


    class LayerRecord(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.LayerRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H6076.EffectLayer(_io__raw_body, self, self._root)
            self.body._read()


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = 1 + self.len_body
            return getattr(self, '_m_encoded_size', None)


    class LayerSelection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.LayerSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.select_type = KaitaiStream.resolve_enum(shared_values.SharedValues.SelectType, self._io.read_u1())
            _on = self.select_type
            if _on == shared_values.SharedValues.SelectType.customize_segment:
                pass
                self.parameters = H6076.CustomSelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.segment:
                pass
                self.parameters = H6076.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_continuously:
                pass
                self.parameters = H6076.QuantitySelection(self._io, self, self._root)
                self.parameters._read()
            elif _on == shared_values.SharedValues.SelectType.select_ic_randomly:
                pass
                self.parameters = H6076.RandomSelection(self._io, self, self._root)
                self.parameters._read()
            else:
                pass
                self.parameters = H6076.UnknownSelection(self._io, self, self._root)
                self.parameters._read()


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


    class LayeredEffect(KaitaiStruct):
        """Layer-record container used by type-2 catalogue scenes and by Workshop uploads. Both use upload subtype 2.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.LayeredEffect, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = H6076.LayerRecord(self._io, self, self._root)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.records)):
                pass
                self.records[i]._fetch_instances()

            for i in range(len(self.padding)):
                pass


        @property
        def header_size(self):
            if hasattr(self, '_m_header_size'):
                return self._m_header_size

            self._m_header_size = 1
            return getattr(self, '_m_header_size', None)


    class ModeIndicator(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.ModeIndicator, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class ModeReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.ModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(bulk_status.BulkStatus.Mode, self._io.read_u1())
            _on = self.mode
            if _on == bulk_status.BulkStatus.Mode.big_endian_static:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.BulkStatusStaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == bulk_status.BulkStatus.Mode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == bulk_status.BulkStatus.Mode.music:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.FloorMusicReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == bulk_status.BulkStatus.Mode.music_indicator:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.ModeIndicator(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == bulk_status.BulkStatus.Mode.rhythm_flag_music:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.FloorMusicReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == bulk_status.BulkStatus.Mode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == bulk_status.BulkStatus.Mode.static:
                pass
                self._raw_mode_body = self._io.read_bytes_full()
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6076.ModeIndicator(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            _on = self.mode
            if _on == bulk_status.BulkStatus.Mode.big_endian_static:
                pass
                self.mode_body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Mode.diy:
                pass
                self.mode_body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Mode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Mode.music_indicator:
                pass
                self.mode_body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Mode.rhythm_flag_music:
                pass
                self.mode_body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Mode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == bulk_status.BulkStatus.Mode.static:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


    class Movement(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.Movement, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.flags = H6076.MovementFlags(self._io, self, self._root)
            self.flags._read()
            self.interval = self._io.read_u1()
            self.speed = self._io.read_u1()


        def _fetch_instances(self):
            pass
            self.flags._fetch_instances()


    class MovementFlags(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MovementFlags, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_high = self._io.read_bits_int_be(3)
            self.enabled = self._io.read_bits_int_be(1) != 0
            self.unknown_middle = self._io.read_bits_int_be(1) != 0
            self.enter_exit_effect = self._io.read_bits_int_be(1) != 0
            self.direction = self._io.read_bits_int_be(2)


        def _fetch_instances(self):
            pass


    class Multi(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(standard_commands.StandardCommands.MultiSub, self._io.read_u1())
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.rhythm_flag_music) or (self.sub == standard_commands.StandardCommands.MultiSub.static)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6076.DiySelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.rhythm_flag_music:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6076.RhythmFlagMusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6076.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6076.StaticCmd(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            else:
                pass
                self.sub_body = self._io.read_bytes(16)


        def _fetch_instances(self):
            pass
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self.sub_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.MultiSub.rhythm_flag_music:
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


    class MusicBody(KaitaiStruct):
        """Music companion body (upload subtype 0x41). Preset bytes and the palette-relative layout are evidenced; the per-mode tail field names are reconstructed. A structurally valid alternative palette or tail does not qualify model-specific bounds, defaults, style, companion values or physical IC geometry.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicBody, self).__init__(_io)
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
                self.tail = H6076.BloomTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.day_and_night:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.DayAndNightTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.energetic:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.EnergeticTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.fountain:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.FountainTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.hopping:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.HoppingTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys_alternate:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.separation:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.SeparationTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.shiny:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.ShinyTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.sprawl:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6076.SprawlTail(_io__raw_tail, self, self._root)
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


        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = ((2 + self.num_palette * 3) + self.tail_len) + len(self.padding)
            return getattr(self, '_m_encoded_size', None)

        @property
        def tail_len(self):
            if hasattr(self, '_m_tail_len'):
                return self._m_tail_len

            self._m_tail_len = (9 if self.mode == selectors.Selectors.MusicMode.hopping else (5 if  ((self.mode == selectors.Selectors.MusicMode.piano_keys) or (self.mode == selectors.Selectors.MusicMode.piano_keys_alternate))  else (4 if self.mode == selectors.Selectors.MusicMode.fountain else (3 if self.mode == selectors.Selectors.MusicMode.separation else (3 if self.mode == selectors.Selectors.MusicMode.shiny else (3 if self.mode == selectors.Selectors.MusicMode.day_and_night else (2 if self.mode == selectors.Selectors.MusicMode.energetic else (2 if self.mode == selectors.Selectors.MusicMode.bloom else (1 if self.mode == selectors.Selectors.MusicMode.sprawl else 0)))))))))
            return getattr(self, '_m_tail_len', None)


    class MusicGroupCommand(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupCommand, self).__init__(_io)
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
                self.body = H6076.MusicGroupLevel(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupConnection(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupFlag(_io__raw_body, self, self._root)
                self.body._read()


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


    class MusicGroupConnection(KaitaiStruct):
        """Connects or disconnects one member, numbered from 0 in group order."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupConnection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.member = self._io.read_u1()
            self.connected = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class MusicGroupConnections(KaitaiStruct):
        """One byte per member slot, in group order; zero means not connected."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupConnections, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.connected = []
            for i in range(10):
                self.connected.append(self._io.read_u1())

            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            for i in range(len(self.connected)):
                pass



    class MusicGroupFlag(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupFlag, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class MusicGroupLevel(KaitaiStruct):
        """Sets one position's brightness; position 0 is the lamp itself, or the whole group with one brightness."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupLevel, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = self._io.read_u1()
            self.position = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class MusicGroupLevels(KaitaiStruct):
        """Brightness by position; position 0 is the lamp itself, then each member in group order."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupLevels, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = []
            i = 0
            while not self._io.is_eof():
                self.level.append(self._io.read_u1())
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.level)):
                pass



    class MusicGroupQuery(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupQuery, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



    class MusicGroupReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupReply, self).__init__(_io)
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
                self.body = H6076.MusicGroupLevels(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == dreamview_module.DreamviewModule.Selector.members:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupConnections(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupFlag(_io__raw_body, self, self._root)
                self.body._read()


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


    class MusicGroupReport(KaitaiStruct):
        """The group was switched on or off elsewhere."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.MusicGroupReport, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(lamp_reports.LampReports.DreamviewKind, self._io.read_u1())
            if self.kind == lamp_reports.LampReports.DreamviewKind.switch:
                pass
                self.is_on = self._io.read_u1()

            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            if self.kind == lamp_reports.LampReports.DreamviewKind.switch:
                pass



    class Notify(KaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io, _parent=None, _root=None):
            super(H6076.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.bulk) or (self.header == framing.Framing.Prefix.report)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.BulkStatusFrameReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.StatusReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.LampReportsReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.AckReply(int(self.header), _io__raw_body, self, self._root)
                self.body._read()
            self.checksum = self._io.read_u1()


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


    class PaintDiy(KaitaiStruct):
        """Painted DIY body (upload subtype 3)."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PaintDiy, self).__init__(_io)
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
                _t_groups = H6076.PaintGroup(self._io, self, self._root)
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



        def _fetch_instances(self):
            pass
            self.background._fetch_instances()
            for i in range(len(self.groups)):
                pass
                self.groups[i]._fetch_instances()

            for i in range(len(self.padding)):
                pass



    class PaintGroup(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PaintGroup, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_segment_indices = self._io.read_u1()
            self.fill = shared_values.SharedValues.Rgb(self._io)
            self.fill._read()
            self.segment_indices = []
            for i in range(self.num_segment_indices):
                self.segment_indices.append(self._io.read_u1())



        def _fetch_instances(self):
            pass
            self.fill._fetch_instances()
            for i in range(len(self.segment_indices)):
                pass



    class PaletteDiy(KaitaiStruct):
        """Single-family (family != 0xff) and combined-family DIY bodies (upload subtype 4)."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PaletteDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.DiyFamily, self._io.read_u1())
            _on = self.family
            if _on == effect_bodies.EffectBodies.DiyFamily.combined:
                pass
                self.body = H6076.CombinedDiy(self._io, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.DiyFamily.strike:
                pass
                self.body = H6076.StrikeDiy(self._io, self, self._root)
                self.body._read()
            else:
                pass
                self.body = H6076.SingleDiy(self._io, self, self._root)
                self.body._read()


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


    class PaletteScene(KaitaiStruct):
        """Type-1 catalogue scene body (upload subtype 1)."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PaletteScene, self).__init__(_io)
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
                    _t_steps = H6076.PaletteStep(self._io, self, self._root)
                    try:
                        _t_steps._read()
                    finally:
                        self.steps.append(_t_steps)
                elif _on == 1:
                    pass
                    _t_steps = H6076.PaletteStepInlineColour(self._io, self, self._root)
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



    class PaletteStep(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PaletteStep, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()
            self.value = self._io.read_u2le()


        def _fetch_instances(self):
            pass
            self.colour._fetch_instances()


    class PaletteStepInlineColour(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PaletteStepInlineColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.param = H6076.PaletteStep(self._io, self, self._root)
            self.param._read()
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()
            if self._parent.colour_stride == 5:
                pass
                self.unknown_extra = self._io.read_u2le()



        def _fetch_instances(self):
            pass
            self.param._fetch_instances()
            self.colour._fetch_instances()
            if self._parent.colour_stride == 5:
                pass



    class PartStatusReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PartStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.enabled = self._io.read_bits_int_be(1) != 0


        def _fetch_instances(self):
            pass


    class PartsReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PartsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.parts = []
            i = 0
            while not self._io.is_eof():
                _t_parts = H6076.PartStatusReply(self._io, self, self._root)
                try:
                    _t_parts._read()
                finally:
                    self.parts.append(_t_parts)
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.parts)):
                pass
                self.parts[i]._fetch_instances()



    class PianoKeysTail(KaitaiStruct):
        """Piano Keys tail; off_maximum = max(off_minimum, key_count / 2). Speed and off-minimum are reconstructed."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PianoKeysTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.gradient = self._io.read_u1()
            self.key_count = self._io.read_u1()
            self.speed = self._io.read_u1()
            self.off_minimum = self._io.read_u1()
            self.off_maximum = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class PowerCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class PowerOnReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PowerOnReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_prefix = self._io.read_u1()
            self.state = KaitaiStream.resolve_enum(power_on.PowerOn.PowerOnState, self._io.read_u1())
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class PowerReply(KaitaiStruct):
        """Only the first byte is power."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class QuantitySelection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.QuantitySelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.quantity = self._io.read_u2be()


        def _fetch_instances(self):
            pass


    class RandomSelection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.RandomSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.maximum = self._io.read_u1()
            self.minimum = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class RhythmFlagMusicSelector(KaitaiStruct):
        """Music selector carried under sub-command 0x0f. Inline modes carry their fixed-colour flag and optional RGB inline (rhythm also carries a leading dynamic flag: 1 dynamic, 0 calm); companion-backed modes carry only mode and sensitivity.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.RhythmFlagMusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(selectors.Selectors.RhythmFlagMusicMode, self._io.read_u1())
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/rhythm_flag_music_selector/seq/1")
            if self.mode_id == selectors.Selectors.RhythmFlagMusicMode.rhythm:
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



        def _fetch_instances(self):
            pass
            if self.mode_id == selectors.Selectors.RhythmFlagMusicMode.rhythm:
                pass

            if self.has_inline_colour:
                pass

            if  ((self.has_inline_colour) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()


        @property
        def has_inline_colour(self):
            if hasattr(self, '_m_has_inline_colour'):
                return self._m_has_inline_colour

            self._m_has_inline_colour =  ((self.mode_id == selectors.Selectors.RhythmFlagMusicMode.energetic) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.hopping) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.rhythm) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.beat) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.spray) or (self.mode_id == selectors.Selectors.RhythmFlagMusicMode.bounce)) 
            return getattr(self, '_m_has_inline_colour', None)


    class SceneReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SceneWithMusic(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SceneWithMusic, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self.music_code = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SegmentMask(KaitaiStruct):
        """Least-significant-bit-first selection of logical segments, little endian over every byte the body has left; a lamp with few segments leaves the high bytes zero.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SegmentMask, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.bits = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SegmentPageReply(KaitaiStruct):
        """Brightness and colour by segment. A page can have more slots than segments;
        the unused bytes are kept but never read as segments.
        """
        def __init__(self, segment_count, group_size, _io, _parent=None, _root=None):
            super(H6076.SegmentPageReply, self).__init__(_io)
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
                _t_segments = H6076.SegmentRecordReply(self._io, self, self._root)
                try:
                    _t_segments._read()
                finally:
                    self.segments.append(_t_segments)

            self.unused = []
            for i in range((4 - self.num_segments) * 4):
                self.unused.append(self._io.read_u1())



        def _fetch_instances(self):
            pass
            for i in range(len(self.segments)):
                pass
                self.segments[i]._fetch_instances()

            for i in range(len(self.unused)):
                pass


        @property
        def num_segments(self):
            """Meaningful record count, independent of unused wire slots and record values."""
            if hasattr(self, '_m_num_segments'):
                return self._m_num_segments

            self._m_num_segments = (self.group_size if self.group * self.group_size <= self.segment_count else self.segment_count - (self.group - 1) * self.group_size)
            return getattr(self, '_m_num_segments', None)


    class SegmentQueryBody(KaitaiStruct):
        """Selects one of the model's segment reply groups."""
        def __init__(self, group_count, _io, _parent=None, _root=None):
            super(H6076.SegmentQueryBody, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass



    class SegmentRecordReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SegmentRecordReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.brightness = self._io.read_u1()
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()


        def _fetch_instances(self):
            pass
            self.colour._fetch_instances()


    class SegmentsReply(KaitaiStruct):
        def __init__(self, segment_count, group_size, _io, _parent=None, _root=None):
            super(H6076.SegmentsReply, self).__init__(_io)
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
                _t_segments = H6076.SegmentRecordReply(self._io, self, self._root)
                try:
                    _t_segments._read()
                finally:
                    self.segments.append(_t_segments)

            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            for i in range(len(self.segments)):
                pass
                self.segments[i]._fetch_instances()



    class SeparationTail(KaitaiStruct):
        """Separation tail; gradient speed depends on physical IC count."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SeparationTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.point = self._io.read_u1()
            self.gradient = self._io.read_u1()
            self.speed = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class ShinyTail(KaitaiStruct):
        """Shiny tail: minimum brightness, maximum brightness and speed (speed reconstructed)."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.ShinyTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.minimum_brightness = self._io.read_u1()
            self.maximum_brightness = self._io.read_u1()
            self.speed = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class SingleDiy(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SingleDiy, self).__init__(_io)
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
            self.palette = H6076.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/single_diy/seq/4")
                i += 1



        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()
            for i in range(len(self.padding)):
                pass



    class SprawlTail(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SprawlTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.start_point = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.MusicStartPoint, self._io.read_u1())
            if not isinstance(self.start_point, effect_bodies.EffectBodies.MusicStartPoint):
                raise kaitaistruct.ValidationNotInEnumError(self.start_point, self._io, u"/types/sprawl_tail/seq/0")


        def _fetch_instances(self):
            pass


    class StaticBrightness(KaitaiStruct):
        """Segment-relative brightness, not the level of a white colour-temperature mode. It compounds with master brightness.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.StaticBrightness, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self._raw_mask = self._io.read_bytes_full()
            _io__raw_mask = KaitaiStream(BytesIO(self._raw_mask))
            self.mask = H6076.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()


        def _fetch_instances(self):
            pass
            self.mask._fetch_instances()


    class StaticCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.StaticCmd, self).__init__(_io)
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
                self.static_body = H6076.StaticBrightness(_io__raw_static_body, self, self._root)
                self.static_body._read()
            elif _on == standard_commands.StandardCommands.StaticSub.colour:
                pass
                self._raw_static_body = self._io.read_bytes(15)
                _io__raw_static_body = KaitaiStream(BytesIO(self._raw_static_body))
                self.static_body = H6076.StaticColour(_io__raw_static_body, self, self._root)
                self.static_body._read()
            else:
                pass
                self.static_body = self._io.read_bytes(15)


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


    class StaticColour(KaitaiStruct):
        """A Kelvin write carries constant white as its direct RGB; the device stores the preview colour as the rendered companion.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.StaticColour, self).__init__(_io)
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
            self.mask = H6076.SegmentMask(_io__raw_mask, self, self._root)
            self.mask._read()


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()
            self.mask._fetch_instances()


    class StaticReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.StaticReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = self._io.read_u1()
            self.kelvin = self._io.read_s2be()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class StatusQuery(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.gradual) or (self.domain == standard_queries.StandardQueries.Domain.segments) or (self.domain == standard_queries.StandardQueries.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.ColourModeQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.HardwareQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.SegmentQueryBody(2, _io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)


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
            elif _on == standard_queries.StandardQueries.Domain.gradual:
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


    class StatusReply(KaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io, _parent=None, _root=None):
            super(H6076.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.gradual) or (self.domain == standard_status.StandardStatus.Domain.segments) or (self.domain == standard_status.StandardStatus.Domain.dreamview_module)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.ColourModeReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.dreamview_module:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicGroupReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.FlagReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.HardwareVersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.segments:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.SegmentPageReply(self.segment_count, self.segment_group_size, _io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)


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
            elif _on == standard_status.StandardStatus.Domain.gradual:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.hardware:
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


    class StrikeDiy(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.StrikeDiy, self).__init__(_io)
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
            self.palette = H6076.DiyPalette(_io__raw_palette, self, self._root)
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



        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()
            for i in range(len(self.padding)):
                pass



    class SwitchesReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.SwitchesReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.is_on = self._io.read_bits_int_be(1) != 0
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class UnknownSelection(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.UnknownSelection, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.parameters = self._io.read_bytes(2)


        def _fetch_instances(self):
            pass


    class UploadBody(KaitaiStruct):
        """A reassembled upload, including its zero padding to whole frames."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_scene) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.layered_effect) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.paint_diy) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_diy) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.layered_effect:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.LayeredEffect(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.MusicBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.paint_diy:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.PaintDiy(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.PaletteDiy(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.PaletteScene(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()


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
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
                pass
                self.body._fetch_instances()
            else:
                pass


    class VersionReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.VersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.text_bytes = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class Write(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.Write, self).__init__(_io)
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
                self.body = H6076.BulkQuery(_io__raw_body, self, self._root)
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
                self.body = H6076.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6076.StatusQuery(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(18)
            self.checksum = self._io.read_u1()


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


    class ZeroBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6076.ZeroBody, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            for i in range(len(self.zeros)):
                pass




