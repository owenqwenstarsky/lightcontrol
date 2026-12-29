# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO
from . import effect_bodies
from . import framing
from . import lamp_reports
from . import shared_values
from . import standard_commands
from . import standard_queries
from . import standard_status
from . import upload
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H6008(KaitaiStruct):
    """The H6008 Smart LED Bulb is a single RGBWW bulb with whole-bulb dimming, RGB colour, 2700–6500 K white, built-in scenes and custom palette effects. BLE Wi-Fi component revision reads (0x20 and 0x21) do not govern these controls.
    """

    class PaletteFamily(IntEnum):
        fade = 0
        jumping = 1
        blinking = 2
        breathe = 5
        combined = 255
    def __init__(self, _io, _parent=None, _root=None):
        super(H6008, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass


    def _fetch_instances(self):
        pass

    class AckReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.AckReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = self._io.read_u1()
            self.status = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass

        @property
        def is_success(self):
            if hasattr(self, '_m_is_success'):
                return self._m_is_success

            self._m_is_success = self.status == 0
            return getattr(self, '_m_is_success', None)


    class BrightnessCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.BrightnessCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, self._io, u"/types/brightness_cmd/seq/0")
            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


    class BrightnessReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class BrightnessReport(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.BrightnessReport, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.raw = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass

        @property
        def value(self):
            if hasattr(self, '_m_value'):
                return self._m_value

            self._m_value = (1 if self.raw == 0 else self.raw)
            return getattr(self, '_m_value', None)


    class ColourCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.ColourCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb_direct = shared_values.SharedValues.Rgb(self._io)
            self.rgb_direct._read()
            self.kelvin = self._io.read_u2be()
            _ = self.kelvin
            if not  ((_ == 0) or ( ((_ >= 2700) and (_ <= 6500) and (_ % 100 == 0)) )) :
                raise kaitaistruct.ValidationExprError(self.kelvin, self._io, u"/types/colour_cmd/seq/1")
            self.rgb_preview = shared_values.SharedValues.Rgb(self._io)
            self.rgb_preview._read()
            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            self.rgb_direct._fetch_instances()
            self.rgb_preview._fetch_instances()
            self.padding._fetch_instances()


    class ColourModeQuery(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.ColourModeQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = KaitaiStream.resolve_enum(standard_queries.StandardQueries.ColourRequest, self._io.read_u1())
            if not  ((self.selector == standard_queries.StandardQueries.ColourRequest.flagged)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, self._io, u"/types/colour_mode_query/seq/0")
            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


    class ColourModeReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.ColourModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(standard_status.StandardStatus.ColourMode, self._io.read_u1())
            _on = self.mode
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
                self.mode_body = H6008.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.early_music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6008.MusicReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.early_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.SignedKelvinReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.legacy_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.SignedKelvinReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.masked_music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6008.MusicReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6008.MusicReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6008.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.single_music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6008.MusicReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.SignedKelvinReply(_io__raw_mode_body)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.styled_music:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6008.MusicReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = standard_status.StandardStatus.SignedKelvinReply(_io__raw_mode_body)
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
            elif _on == standard_status.StandardStatus.ColourMode.early_music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.early_static:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.legacy_static:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.masked_music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.single_music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.static:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.styled_music:
                pass
                self.mode_body._fetch_instances()
            elif _on == standard_status.StandardStatus.ColourMode.whole_static:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


    class CombinedFamilies(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.CombinedFamilies, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_families = self._io.read_u1()
            _ = self.len_families
            if not  ((_ >= 2) and (_ <= 8) and (_ % 2 == 0)) :
                raise kaitaistruct.ValidationExprError(self.len_families, self._io, u"/types/combined_families/seq/0")
            self.families = []
            for i in range(self.len_families // 2):
                _t_families = H6008.FamilyVariant(self._io, self, self._root)
                try:
                    _t_families._read()
                finally:
                    self.families.append(_t_families)



        def _fetch_instances(self):
            pass
            for i in range(len(self.families)):
                pass
                self.families[i]._fetch_instances()



    class CommandWrite(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(standard_commands.StandardCommands.CommandOp, self._io.read_u1())
            if not  ((self.opcode == standard_commands.StandardCommands.CommandOp.power) or (self.opcode == standard_commands.StandardCommands.CommandOp.brightness) or (self.opcode == standard_commands.StandardCommands.CommandOp.multi)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == standard_commands.StandardCommands.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.BrightnessCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.PowerCmd(_io__raw_body, self, self._root)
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
            elif _on == standard_commands.StandardCommands.CommandOp.multi:
                pass
                self.body._fetch_instances()
            elif _on == standard_commands.StandardCommands.CommandOp.power:
                pass
                self.body._fetch_instances()
            else:
                pass


    class DiyCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.DiyCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


    class DiyReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.DiyReply, self).__init__(_io)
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


    class FamilyVariant(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.FamilyVariant, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = KaitaiStream.resolve_enum(H6008.PaletteFamily, self._io.read_u1())
            if not  ((self.family == H6008.PaletteFamily.fade) or (self.family == H6008.PaletteFamily.jumping) or (self.family == H6008.PaletteFamily.blinking) or (self.family == H6008.PaletteFamily.breathe)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.family, self._io, u"/types/family_variant/seq/0")
            self.variant = self._io.read_bytes(1)
            if not self.variant == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.variant, self._io, u"/types/family_variant/seq/1")


        def _fetch_instances(self):
            pass


    class HardwareQuery(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.HardwareQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(1)
            if not self.selector == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.selector, self._io, u"/types/hardware_query/seq/0")
            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


    class HardwareReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.HardwareReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            if self.first_byte == 3:
                pass
                self.selector = self._io.read_bytes(1)
                if not self.selector == b"\x03":
                    raise kaitaistruct.ValidationNotEqualError(b"\x03", self.selector, self._io, u"/types/hardware_reply/seq/0")

            self.text_bytes = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            if self.first_byte == 3:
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


    class InlinePaletteStep(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.InlinePaletteStep, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.step = H6008.PaletteStep(self._io, self, self._root)
            self.step._read()
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()
            if self._parent.colour_stride == 5:
                pass
                self.extra = self._io.read_u2le()



        def _fetch_instances(self):
            pass
            self.step._fetch_instances()
            self.colour._fetch_instances()
            if self._parent.colour_stride == 5:
                pass



    class LampReport(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.LampReport, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.report = KaitaiStream.resolve_enum(lamp_reports.LampReports.Report, self._io.read_u1())
            if not  ((self.report == lamp_reports.LampReports.Report.brightness)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.report, self._io, u"/types/lamp_report/seq/0")
            _on = self.report
            if _on == lamp_reports.LampReports.Report.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.BrightnessReport(_io__raw_body, self, self._root)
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
            else:
                pass


    class Multi(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(standard_commands.StandardCommands.MultiSub, self._io.read_u1())
            if not  ((self.sub == standard_commands.StandardCommands.MultiSub.scene) or (self.sub == standard_commands.StandardCommands.MultiSub.diy) or (self.sub == standard_commands.StandardCommands.MultiSub.whole_static)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == standard_commands.StandardCommands.MultiSub.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6008.DiyCmd(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6008.SceneCmd(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == standard_commands.StandardCommands.MultiSub.whole_static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6008.ColourCmd(_io__raw_sub_body, self, self._root)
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
            elif _on == standard_commands.StandardCommands.MultiSub.scene:
                pass
                self.sub_body._fetch_instances()
            elif _on == standard_commands.StandardCommands.MultiSub.whole_static:
                pass
                self.sub_body._fetch_instances()
            else:
                pass


    class MusicReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.MusicReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode_id = self._io.read_u1()
            self.sensitivity = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class Notify(KaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io, _parent=None, _root=None):
            super(H6008.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.report)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.StatusReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.LampReport(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.AckReply(_io__raw_body, self, self._root)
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
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.PaletteDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = KaitaiStream.resolve_enum(H6008.PaletteFamily, self._io.read_u1())
            if not  ((self.family == H6008.PaletteFamily.fade) or (self.family == H6008.PaletteFamily.jumping) or (self.family == H6008.PaletteFamily.blinking) or (self.family == H6008.PaletteFamily.breathe) or (self.family == H6008.PaletteFamily.combined)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.family, self._io, u"/types/palette_diy/seq/0")
            self.variant = self._io.read_bytes(1)
            if not self.variant == b"\x00":
                raise kaitaistruct.ValidationNotEqualError(b"\x00", self.variant, self._io, u"/types/palette_diy/seq/1")
            self.speed = self._io.read_u1()
            if not self.speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.speed, self._io, u"/types/palette_diy/seq/2")
            self.len_palette = self._io.read_u1()
            _ = self.len_palette
            if not  ((_ >= 3) and (_ <= 24) and (_ % 3 == 0)) :
                raise kaitaistruct.ValidationExprError(self.len_palette, self._io, u"/types/palette_diy/seq/3")
            self.colours = []
            for i in range(self.len_palette // 3):
                _t_colours = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_colours._read()
                finally:
                    self.colours.append(_t_colours)

            if self.family == H6008.PaletteFamily.combined:
                pass
                self.combined = H6008.CombinedFamilies(self._io, self, self._root)
                self.combined._read()

            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()

            if self.family == H6008.PaletteFamily.combined:
                pass
                self.combined._fetch_instances()

            self.padding._fetch_instances()


    class PaletteScene(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.PaletteScene, self).__init__(_io)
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
                    _t_steps = H6008.PaletteStep(self._io, self, self._root)
                    try:
                        _t_steps._read()
                    finally:
                        self.steps.append(_t_steps)
                elif _on == 1:
                    pass
                    _t_steps = H6008.InlinePaletteStep(self._io, self, self._root)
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


            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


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


            self.padding._fetch_instances()


    class PaletteStep(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.PaletteStep, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.colour = shared_values.SharedValues.Rgb(self._io)
            self.colour._read()
            self.value = self._io.read_u2le()


        def _fetch_instances(self):
            pass
            self.colour._fetch_instances()


    class PowerCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            if not  ((self.is_on == 0) or (self.is_on == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.is_on, self._io, u"/types/power_cmd/seq/0")
            self.padding = H6008.ZeroBody(self._io, self, self._root)
            self.padding._read()


        def _fetch_instances(self):
            pass
            self.padding._fetch_instances()


    class PowerReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SceneCmd(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.SceneCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self.music_code = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class SceneReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class StatusQuery(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_queries.StandardQueries.Domain, self._io.read_u1())
            if not  ((self.domain == standard_queries.StandardQueries.Domain.power) or (self.domain == standard_queries.StandardQueries.Domain.brightness) or (self.domain == standard_queries.StandardQueries.Domain.colour_mode) or (self.domain == standard_queries.StandardQueries.Domain.firmware) or (self.domain == standard_queries.StandardQueries.Domain.hardware)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.ColourModeQuery(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.HardwareQuery(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == standard_queries.StandardQueries.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == standard_queries.StandardQueries.Domain.hardware:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()


    class StatusReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(standard_status.StandardStatus.Domain, self._io.read_u1())
            if not  ((self.domain == standard_status.StandardStatus.Domain.power) or (self.domain == standard_status.StandardStatus.Domain.brightness) or (self.domain == standard_status.StandardStatus.Domain.colour_mode) or (self.domain == standard_status.StandardStatus.Domain.firmware) or (self.domain == standard_status.StandardStatus.Domain.hardware)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == standard_status.StandardStatus.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.ColourModeReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.HardwareReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == standard_status.StandardStatus.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.PowerReply(_io__raw_body, self, self._root)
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


    class UploadBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(effect_bodies.EffectBodies.UploadSubtype, self._io.read_u1())
            if not  ((self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_scene) or (self.subtype == effect_bodies.EffectBodies.UploadSubtype.palette_diy)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.PaletteDiy(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.PaletteScene(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            _on = self.subtype
            if _on == effect_bodies.EffectBodies.UploadSubtype.palette_diy:
                pass
                self.body._fetch_instances()
            elif _on == effect_bodies.EffectBodies.UploadSubtype.palette_scene:
                pass
                self.body._fetch_instances()
            else:
                pass


    class VersionReply(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.VersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.text_bytes = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class Write(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.Write, self).__init__(_io)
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
                self.body = H6008.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6008.StatusQuery(_io__raw_body, self, self._root)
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
            elif _on == framing.Framing.Prefix.query:
                pass
                self.body._fetch_instances()
            else:
                pass


    class ZeroBody(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(H6008.ZeroBody, self).__init__(_io)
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




