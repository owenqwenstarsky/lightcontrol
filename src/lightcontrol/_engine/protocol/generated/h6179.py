# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO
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


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H6179(KaitaiStruct):
    """An LED strip that adds coloured backlighting behind a TV."""
    def __init__(self, _io, _parent=None, _root=None):
        super(H6179, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass


    def _fetch_instances(self):
        pass

    class AckReply(KaitaiStruct):
        def __init__(self, protocol, _io, _parent=None, _root=None):
            super(H6179.AckReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.protocol = protocol

        def _read(self):
            self.opcode = self._io.read_u1()
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass
                self.unknown_upload_prefix = self._io.read_u1()

            self.status = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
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


    class BloomTail(KaitaiStruct):
        """Bloom tail; explicit styles set both speeds. Variable no-rhythm speed is reconstructed."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.BloomTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.no_rhythm_speed = self._io.read_u1()
            self.rhythm_speed = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class BrightnessRegister(KaitaiStruct):
        """A register the lamp scales to its own range, not a percentage."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.BrightnessRegister, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.register = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes(self.tail_size)


        def _fetch_instances(self):
            pass

        @property
        def tail_size(self):
            if hasattr(self, '_m_tail_size'):
                return self._m_tail_size

            self._m_tail_size = 16
            return getattr(self, '_m_tail_size', None)


    class BrightnessReply(KaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class Colour(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.Colour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb_direct = shared_values.SharedValues.Rgb(self._io)
            self.rgb_direct._read()
            self.kelvin = self._io.read_u2be()
            self.rgb_preview = shared_values.SharedValues.Rgb(self._io)
            self.rgb_preview._read()
            self.unknown_tail = self._io.read_bytes(8)


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()


    class ColourModeQueryBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.ColourModeQueryBody, self).__init__(_io)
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



    class CombinedDiy(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.CombinedDiy, self).__init__(_io)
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
            self.palette = H6179.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.seqlen = self._io.read_u1()
            _ = self.seqlen
            if not _ % 2 == 0:
                raise kaitaistruct.ValidationExprError(self.seqlen, self._io, u"/types/combined_diy/seq/4")
            self.pairs = []
            for i in range(self.seqlen // 2):
                _t_pairs = H6179.FamilyVariant(self._io, self, self._root)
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
            super(H6179.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(standard_commands.StandardCommands.CommandOp, self._io.read_u1())
            if not  ((self.opcode == standard_commands.StandardCommands.CommandOp.power) or (self.opcode == standard_commands.StandardCommands.CommandOp.brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.multi) or (self.opcode == standard_commands.StandardCommands.CommandOp.current_limit)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.BrightnessRegister(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.current_limit:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.FlagCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.PowerCmd(_io__raw_body, self, self._root)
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
            elif _on == standard_commands.StandardCommands.CommandOp.current_limit:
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


    class CurrentLimitReply(KaitaiStruct):
        """Only a first byte of 1 enables the current limit; the reference ignores the remaining bytes."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.CurrentLimitReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class DayAndNightTail(KaitaiStruct):
        """Day and Night tail; piece count is not logical segment count."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.DayAndNightTail, self).__init__(_io)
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
            super(H6179.DetailReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = KaitaiStream.resolve_enum(lamp_reports.LampReports.DetailKind, self._io.read_u1())
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.LightStatusReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            _on = self.kind
            if _on == lamp_reports.LampReports.DetailKind.light_status:
                pass
                self.body._fetch_instances()
            else:
                pass


    class DeviceInfoReply(KaitaiStruct):
        """Selector 0x02 carries an 8-byte serial. Hardware text may omit the query tag."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.DeviceInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            if self.first_byte == 2:
                pass
                self.selector = self._io.read_u1()

            if self.first_byte == 2:
                pass
                self.serial = self._io.read_bytes(8)

            if self.first_byte != 2:
                pass
                self.version_bytes = self._io.read_bytes_full()

            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            if self.first_byte == 2:
                pass

            if self.first_byte == 2:
                pass

            if self.first_byte != 2:
                pass

            _ = self.first_byte
            if hasattr(self, '_m_first_byte'):
                pass


        @property
        def first_byte(self):
            if hasattr(self, '_m_first_byte'):
                return self._m_first_byte

            _pos = self._io.pos()
            self._io.seek(0)
            self._m_first_byte = self._io.read_u1()
            self._io.seek(_pos)
            return getattr(self, '_m_first_byte', None)


    class DiyPalette(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.DiyPalette, self).__init__(_io)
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
            super(H6179.DiyReply, self).__init__(_io)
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
            super(H6179.DiySelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()


        def _fetch_instances(self):
            pass


    class EarlyPalette(KaitaiStruct):
        def __init__(self, allowed, _io, _parent=None, _root=None):
            super(H6179.EarlyPalette, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.allowed = allowed

        def _read(self):
            self.destination = self._io.read_u1()
            _ = self.destination
            if not  ((_ == int(effect_bodies.EffectBodies.DiyDestination.fixed)) or (self.allowed == effect_bodies.EffectBodies.DestinationPolicy.unrestricted) or ( ((self.allowed == effect_bodies.EffectBodies.DestinationPolicy.numbered) and (_ >= 1) and (_ <= 240)) )) :
                raise kaitaistruct.ValidationExprError(self.destination, self._io, u"/types/early_palette/seq/0")
            self.body = H6179.PaletteDiy(self._io, self, self._root)
            self.body._read()


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


    class EarlyUploadBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.EarlyUploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.palette = H6179.EarlyPalette(effect_bodies.EffectBodies.DestinationPolicy.fixed, self._io, self, self._root)
            self.palette._read()


        def _fetch_instances(self):
            pass
            self.palette._fetch_instances()


    class EnergeticTail(KaitaiStruct):
        """The fixed colour is truncated to the low byte of its packed RGB value."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.EnergeticTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.fixed_colour = self._io.read_u1()
            self.colour_low_byte = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class FamilyVariant(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.FamilyVariant, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = self._io.read_u1()
            self.variant = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class FlagCmd(KaitaiStruct):
        """Boolean register body; byte 0 carries 0 or 1 and the remaining bytes are zero."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.FlagCmd, self).__init__(_io)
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



    class FountainTail(KaitaiStruct):
        """Fountain tail: start point, piece length (reconstructed), piece count and speed."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.FountainTail, self).__init__(_io)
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
            super(H6179.HardwareQueryBody, self).__init__(_io)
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



    class HoppingTail(KaitaiStruct):
        """Hopping tail: background RGB, relative brightness, speed and piece bounds (speed and piece ranges reconstructed)."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.HoppingTail, self).__init__(_io)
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
            super(H6179.LampReportsBrightnessReply, self).__init__(_io)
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
            super(H6179.LampReportsReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.report = KaitaiStream.resolve_enum(lamp_reports.LampReports.Report, self._io.read_u1())
            if not  ((self.report == lamp_reports.LampReports.Report.brightness) or (self.report == lamp_reports.LampReports.Report.detail)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, self._io, u"/types/lamp_reports_reply/seq/0")
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == lamp_reports.LampReports.Report.detail:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.DetailReply(_io__raw_body, self, self._root)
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
            else:
                pass


    class LightStatusReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.LightStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.is_on = self._io.read_bits_int_be(1) != 0
            self.parts = []
            i = 0
            while not self._io.is_eof():
                _t_parts = H6179.PartStatusReply(self._io, self, self._root)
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



    class ModeReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.ModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = standard_status.StandardStatus.RgbMode(self._io)
            self.header._read()
            _on = self.header.mode
            if _on == standard_status.StandardStatus.ColourMode.big_endian_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.StaticIndicator(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6179.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.RgbMusicReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6179.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.SelectableColourReply(_io__raw_mode_body)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes(16)


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            _on = self.header.mode
            if _on == standard_status.StandardStatus.ColourMode.big_endian_static:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.diy:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                self.mode_body._fetch_instances()
            else:
                pass

        @property
        def colour_only(self):
            if hasattr(self, '_m_colour_only'):
                return self._m_colour_only

            self._m_colour_only = self.header.colour_only
            return getattr(self, '_m_colour_only', None)

        @property
        def mode(self):
            if hasattr(self, '_m_mode'):
                return self._m_mode

            self._m_mode = self.header.mode
            return getattr(self, '_m_mode', None)

        @property
        def selector(self):
            if hasattr(self, '_m_selector'):
                return self._m_selector

            self._m_selector = self.header.selector
            return getattr(self, '_m_selector', None)


    class Multi(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = self._io.read_u1()
            if not  ((self.sub == 4) or (self.sub == 10) or (self.sub == 13) or (self.sub == 14) or (self.sub == 19)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == 10:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6179.DiySelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == 13:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6179.Colour(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == 14:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6179.StyledMusic(False, _io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == 19:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6179.MusicSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == 4:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6179.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            else:
                pass
                self.sub_body = self._io.read_bytes(16)


        def _fetch_instances(self):
            pass
            _on = self.sub
            if _on == 10:
                pass
                self.sub_body._fetch_instances()
            elif _on == 13:
                pass
                self.sub_body._fetch_instances()
            elif _on == 14:
                pass
                self.sub_body._fetch_instances()
            elif _on == 19:
                pass
                self.sub_body._fetch_instances()
            elif _on == 4:
                pass
                self.sub_body._fetch_instances()
            else:
                pass


    class MusicBody(KaitaiStruct):
        """Music companion body (upload subtype 0x41). Preset bytes and the palette-relative layout are evidenced; the per-mode tail field names are reconstructed. A structurally valid alternative palette or tail does not qualify model-specific bounds, defaults, style, companion values or physical IC geometry.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.MusicBody, self).__init__(_io)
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
                self.tail = H6179.BloomTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.day_and_night:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.DayAndNightTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.energetic:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.EnergeticTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.fountain:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.FountainTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.hopping:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.HoppingTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys_alternate:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.separation:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.SeparationTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.shiny:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.ShinyTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.sprawl:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = H6179.SprawlTail(_io__raw_tail, self, self._root)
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


    class MusicSelector(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.MusicSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = H6179.SelectorsMusicSelector(self._io, self, self._root)
            self.selector._read()
            _ = self.selector
            if not  (( (( (( ((_.mode_id == selectors.Selectors.MusicMode.dynamic) or (_.mode_id == selectors.Selectors.MusicMode.soft)) ) and (_.style == 0) and (_.has_fixed_colour <= 1)) ) or (_.mode_id == selectors.Selectors.MusicMode.bloom) or (_.mode_id == selectors.Selectors.MusicMode.shiny)) ) and (_.sensitivity <= 99)) :
                raise kaitaistruct.ValidationExprError(self.selector, self._io, u"/types/music_selector/seq/0")
            self.padding = H6179.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            self.selector._fetch_instances()
            self.padding._fetch_instances()


    class MusicUpload(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.MusicUpload, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.body = H6179.MusicBody(self._io, self, self._root)
            self.body._read()
            _ = self.body
            if not  (( ((1 <= _.num_palette) and (_.num_palette <= 8)) ) and ( ((_.mode == selectors.Selectors.MusicMode.bloom) or (_.mode == selectors.Selectors.MusicMode.shiny)) )) :
                raise kaitaistruct.ValidationExprError(self.body, self._io, u"/types/music_upload/seq/0")


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


    class Notify(KaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io, _parent=None, _root=None):
            super(H6179.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.early_upload) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.report)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.StatusReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.LampReportsReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.AckReply(int(self.header), _io__raw_body, self, self._root)
                self.body._read()
            self.checksum = self._io.read_u1()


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


    class PaletteDiy(KaitaiStruct):
        """Single-family (family != 0xff) and combined-family DIY bodies (upload subtype 4)."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.PaletteDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.DiyFamily, self._io.read_u1())
            _on = self.family
            if _on == effect_bodies.EffectBodies.DiyFamily.combined:
                pass
                self.body = H6179.CombinedDiy(self._io, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.DiyFamily.strike:
                pass
                self.body = H6179.StrikeDiy(self._io, self, self._root)
                self.body._read()
            else:
                pass
                self.body = H6179.SingleDiy(self._io, self, self._root)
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
            super(H6179.PaletteScene, self).__init__(_io)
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
                    _t_steps = H6179.PaletteStep(self._io, self, self._root)
                    try:
                        _t_steps._read()
                    finally:
                        self.steps.append(_t_steps)
                elif _on == 1:
                    pass
                    _t_steps = H6179.PaletteStepInlineColour(self._io, self, self._root)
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
            super(H6179.PaletteStep, self).__init__(_io)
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
            super(H6179.PaletteStepInlineColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.param = H6179.PaletteStep(self._io, self, self._root)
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
            super(H6179.PartStatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_flags = self._io.read_bits_int_be(7)
            self.enabled = self._io.read_bits_int_be(1) != 0


        def _fetch_instances(self):
            pass


    class PianoKeysTail(KaitaiStruct):
        """Piano Keys tail; off_maximum = max(off_minimum, key_count / 2). Speed and off-minimum are reconstructed."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.PianoKeysTail, self).__init__(_io)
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
            super(H6179.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class PowerReply(KaitaiStruct):
        """Only the first byte is power."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SceneReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SceneWithMusic(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.SceneWithMusic, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self.music_code = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SelectorsMusicSelector(KaitaiStruct):
        """Modes with an uploaded body report only the mode and sensitivity. The others add a style, and a colour when the fixed-colour flag is not zero.
        """
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.SelectorsMusicSelector, self).__init__(_io)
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



        def _fetch_instances(self):
            pass
            if self.has_inline_style:
                pass

            if self.has_inline_style:
                pass

            if  ((self.has_inline_style) and (self.has_fixed_colour != 0)) :
                pass
                self.rgb._fetch_instances()


        @property
        def has_inline_style(self):
            if hasattr(self, '_m_has_inline_style'):
                return self._m_has_inline_style

            self._m_has_inline_style =  ((self.mode_id == selectors.Selectors.MusicMode.rhythm) or (self.mode_id == selectors.Selectors.MusicMode.spectrum) or (self.mode_id == selectors.Selectors.MusicMode.energetic) or (self.mode_id == selectors.Selectors.MusicMode.rolling) or (self.mode_id == selectors.Selectors.MusicMode.dynamic) or (self.mode_id == selectors.Selectors.MusicMode.soft)) 
            return getattr(self, '_m_has_inline_style', None)


    class SeparationTail(KaitaiStruct):
        """Separation tail; gradient speed depends on physical IC count."""
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.SeparationTail, self).__init__(_io)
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
            super(H6179.ShinyTail, self).__init__(_io)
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
            super(H6179.SingleDiy, self).__init__(_io)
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
            self.palette = H6179.DiyPalette(_io__raw_palette, self, self._root)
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
            super(H6179.SprawlTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.start_point = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.MusicStartPoint, self._io.read_u1())
            if not isinstance(self.start_point, effect_bodies.EffectBodies.MusicStartPoint):
                raise kaitaistruct.ValidationNotInEnumError(self.start_point, self._io, u"/types/sprawl_tail/seq/0")


        def _fetch_instances(self):
            pass


    class StatusQuery(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware) or (self.domain == standard_queries.StandardQueries.Domain.current_limit)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.ColourModeQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.current_limit:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.HardwareQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.ZeroBody(_io__raw_body, self, self._root)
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
            elif _on == standard_queries.StandardQueries.Domain.current_limit:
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
            else:
                pass


    class StatusReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware) or (self.domain == standard_status.StandardStatus.Domain.current_limit)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.ModeReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.current_limit:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.CurrentLimitReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.DeviceInfoReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.PowerReply(_io__raw_body, self, self._root)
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
            elif _on == standard_status.StandardStatus.Domain.current_limit:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self.body._fetch_instances()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self.body._fetch_instances()
            else:
                pass


    class StrikeDiy(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.StrikeDiy, self).__init__(_io)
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
            self.palette = H6179.DiyPalette(_io__raw_palette, self, self._root)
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



    class StyledMusic(KaitaiStruct):
        def __init__(self, allow_uploaded_modes, _io, _parent=None, _root=None):
            super(H6179.StyledMusic, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.allow_uploaded_modes = allow_uploaded_modes

        def _read(self):
            self.mode_id = KaitaiStream.resolve_enum(selectors.Selectors.MusicMode, self._io.read_u1())
            _ = self.mode_id
            if not  ((self.has_inline_colour) or ( ((self.allow_uploaded_modes) and ( ((_ == selectors.Selectors.MusicMode.bloom) or (_ == selectors.Selectors.MusicMode.shiny)) )) )) :
                raise kaitaistruct.ValidationExprError(self.mode_id, self._io, u"/types/styled_music/seq/0")
            self.sensitivity = self._io.read_u1()
            if not self.sensitivity <= 99:
                raise kaitaistruct.ValidationGreaterThanError(99, self.sensitivity, self._io, u"/types/styled_music/seq/1")
            if self.has_inline_colour:
                pass
                self.has_fixed_colour = self._io.read_u1()
                if not self.has_fixed_colour <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.has_fixed_colour, self._io, u"/types/styled_music/seq/2")

            if  ((self.has_inline_colour) and (self.has_fixed_colour == 1)) :
                pass
                self.rgb = shared_values.SharedValues.Rgb(self._io)
                self.rgb._read()

            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            if self.has_inline_colour:
                pass

            if  ((self.has_inline_colour) and (self.has_fixed_colour == 1)) :
                pass
                self.rgb._fetch_instances()


        @property
        def has_inline_colour(self):
            if hasattr(self, '_m_has_inline_colour'):
                return self._m_has_inline_colour

            self._m_has_inline_colour =  ((self.mode_id == selectors.Selectors.MusicMode.dynamic) or (self.mode_id == selectors.Selectors.MusicMode.soft)) 
            return getattr(self, '_m_has_inline_colour', None)


    class UploadBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_scene) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_diy) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.music_body)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.MusicUpload(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.PaletteDiy(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6179.PaletteScene(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.music_body:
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
            super(H6179.VersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.text_bytes = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class Write(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.Write, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.early_upload) or (self.header == framing.Framing.Prefix.byte_index_upload)) :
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
                self.body = H6179.CommandWrite(_io__raw_body, self, self._root)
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
                self.body = H6179.StatusQuery(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(18)
            self.checksum = self._io.read_u1()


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


    class ZeroBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6179.ZeroBody, self).__init__(_io)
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




