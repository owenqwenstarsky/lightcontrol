# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import effect_bodies
from . import framing
from . import shared_values
from . import standard_queries
from enum import IntEnum
from . import upload


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class H6093(ReadWriteKaitaiStruct):
    """A projector that casts stars and moving colours onto walls and ceilings."""

    class CommandOp(IntEnum):
        power = 1
        brightness = 4
        multi = 5
        delete_preset = 40
        reorder_presets = 41
        projection = 48
        playback = 49
        volume = 50
        disconnect_speaker = 51

    class Domain(IntEnum):
        power = 1
        brightness = 4
        colour_mode = 5
        firmware = 6
        hardware = 7
        preset_count = 36
        preset_scenes = 38
        parts = 52

    class LightPattern(IntEnum):
        fade = 1
        breathe = 2
        blink = 3
        stream = 4

    class Mode(IntEnum):
        scene = 4
        diy = 10
        appearance = 12
        whole_static = 13

    class MovementDirection(IntEnum):
        up = 0
        down = 1

    class PresetOperation(IntEnum):
        count = 36
        scenes = 38
        delete = 40
        reorder = 41

    class ReportKind(IntEnum):
        brightness = 32
        projection_switches = 48
        projector_audio = 49

    class SourceSelection(IntEnum):
        unified = 1
        split = 2

    class UploadKind(IntEnum):
        presets = 11
        appearance = 12
        scene = 88
    def __init__(self, _io=None, _parent=None, _root=None):
        super(H6093, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(H6093, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class AckReply(ReadWriteKaitaiStruct):
        def __init__(self, protocol, _io=None, _parent=None, _root=None):
            super(H6093.AckReply, self).__init__(_io)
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
            self._dirty = False


        def _fetch_instances(self):
            pass
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass



        def _write__seq(self, io=None):
            super(H6093.AckReply, self)._write__seq(io)
            self._io.write_u1(self.opcode)
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
                pass
                self._io.write_u1(self.unknown_upload_prefix)

            self._io.write_u1(self.status)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if  ((self.is_upload) and ( ((self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.music_body)) or (self.opcode == int(effect_bodies.EffectBodies.UploadSubtype.native_layers))) )) :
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

    class Activation(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Activation, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.subtype = KaitaiStream.resolve_enum(H6093.UploadKind, self._io.read_u1())
            if not self.subtype == H6093.UploadKind.appearance:
                raise kaitaistruct.ValidationNotEqualError(H6093.UploadKind.appearance, self.subtype, self._io, u"/types/activation/seq/0")
            self.padding = []
            for i in range(16):
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/activation/seq/1")

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.Activation, self)._write__seq(io)
            self._io.write_u1(int(self.subtype))
            for i in range(len(self.padding)):
                pass
                self._io.write_u1(self.padding[i])



        def _check(self):
            if not self.subtype == H6093.UploadKind.appearance:
                raise kaitaistruct.ValidationNotEqualError(H6093.UploadKind.appearance, self.subtype, None, u"/types/activation/seq/0")
            if len(self.padding) != 16:
                raise kaitaistruct.ConsistencyError(u"padding", 16, len(self.padding))
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/activation/seq/1")

            self._dirty = False


    class Appearance(ReadWriteKaitaiStruct):
        def __init__(self, expanded, _io=None, _parent=None, _root=None):
            super(H6093.Appearance, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.expanded = expanded

        def _read(self):
            self.stars = self._io.read_u1()
            if not self.stars <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.stars, self._io, u"/types/appearance/seq/0")
            self.star_brightness = self._io.read_u1()
            self.flicker = self._io.read_u1()
            if not self.flicker <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.flicker, self._io, u"/types/appearance/seq/2")
            self.flicker_speed = self._io.read_u1()
            self.movement = self._io.read_u1()
            if not self.movement <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.movement, self._io, u"/types/appearance/seq/4")
            self.movement_speed = self._io.read_u1()
            self.aurora = self._io.read_u1()
            if not self.aurora <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.aurora, self._io, u"/types/appearance/seq/6")
            self.aurora_speed = self._io.read_u1()
            if not self.aurora_speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.aurora_speed, self._io, u"/types/appearance/seq/7")
            self.brightness = self._io.read_u1()
            if not self.brightness <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.brightness, self._io, u"/types/appearance/seq/8")
            self.pattern = self._io.read_u1()
            if not self.pattern <= 4:
                raise kaitaistruct.ValidationGreaterThanError(4, self.pattern, self._io, u"/types/appearance/seq/9")
            self.effect_speed = self._io.read_u1()
            if not self.effect_speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.effect_speed, self._io, u"/types/appearance/seq/10")
            if self.expanded:
                pass
                self.split = self._io.read_u1()
                if not self.split <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.split, self._io, u"/types/appearance/seq/11")

            self.coarse = H6093.Palette( ((self.expanded) and (self.split == 1)) , self._io, self, self._root)
            self.coarse._read()
            if  ((self.expanded) and (self.split == 1)) :
                pass
                self.fine = H6093.Palette(True, self._io, self, self._root)
                self.fine._read()

            self.opaque_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.expanded:
                pass

            self.coarse._fetch_instances()
            if  ((self.expanded) and (self.split == 1)) :
                pass
                self.fine._fetch_instances()



        def _write__seq(self, io=None):
            super(H6093.Appearance, self)._write__seq(io)
            self._io.write_u1(self.stars)
            self._io.write_u1(self.star_brightness)
            self._io.write_u1(self.flicker)
            self._io.write_u1(self.flicker_speed)
            self._io.write_u1(self.movement)
            self._io.write_u1(self.movement_speed)
            self._io.write_u1(self.aurora)
            self._io.write_u1(self.aurora_speed)
            self._io.write_u1(self.brightness)
            self._io.write_u1(self.pattern)
            self._io.write_u1(self.effect_speed)
            if self.expanded:
                pass
                self._io.write_u1(self.split)

            self.coarse._write__seq(self._io)
            if  ((self.expanded) and (self.split == 1)) :
                pass
                self.fine._write__seq(self._io)

            self._io.write_bytes(self.opaque_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"opaque_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.stars <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.stars, None, u"/types/appearance/seq/0")
            if not self.flicker <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.flicker, None, u"/types/appearance/seq/2")
            if not self.movement <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.movement, None, u"/types/appearance/seq/4")
            if not self.aurora <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.aurora, None, u"/types/appearance/seq/6")
            if not self.aurora_speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.aurora_speed, None, u"/types/appearance/seq/7")
            if not self.brightness <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.brightness, None, u"/types/appearance/seq/8")
            if not self.pattern <= 4:
                raise kaitaistruct.ValidationGreaterThanError(4, self.pattern, None, u"/types/appearance/seq/9")
            if not self.effect_speed <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.effect_speed, None, u"/types/appearance/seq/10")
            if self.expanded:
                pass
                if not self.split <= 1:
                    raise kaitaistruct.ValidationGreaterThanError(1, self.split, None, u"/types/appearance/seq/11")

            if self.coarse._root != self._root:
                raise kaitaistruct.ConsistencyError(u"coarse", self._root, self.coarse._root)
            if self.coarse._parent != self:
                raise kaitaistruct.ConsistencyError(u"coarse", self, self.coarse._parent)
            if self.coarse.independent !=  ((self.expanded) and (self.split == 1)) :
                raise kaitaistruct.ConsistencyError(u"coarse",  ((self.expanded) and (self.split == 1)) , self.coarse.independent)
            if  ((self.expanded) and (self.split == 1)) :
                pass
                if self.fine._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"fine", self._root, self.fine._root)
                if self.fine._parent != self:
                    raise kaitaistruct.ConsistencyError(u"fine", self, self.fine._parent)
                if self.fine.independent != True:
                    raise kaitaistruct.ConsistencyError(u"fine", True, self.fine.independent)

            self._dirty = False


    class AppearanceQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.AppearanceQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = self._io.read_bytes(1)
            if not self.header == b"\xAC":
                raise kaitaistruct.ValidationNotEqualError(b"\xAC", self.header, self._io, u"/types/appearance_query/seq/0")
            self.body = H6093.AppearanceRequest(self._io, self, self._root)
            self.body._read()
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6093.AppearanceQuery, self)._write__seq(io)
            self._io.write_bytes(self.header)
            self.body._write__seq(self._io)
            self._io.write_u1(self.checksum)


        def _check(self):
            if len(self.header) != 1:
                raise kaitaistruct.ConsistencyError(u"header", 1, len(self.header))
            if not self.header == b"\xAC":
                raise kaitaistruct.ValidationNotEqualError(b"\xAC", self.header, None, u"/types/appearance_query/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class AppearanceReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.AppearanceReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.index = self._io.read_u1()
            _on = self.index
            if _on == 0:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.AppearanceStart(_io__raw_body, self, self._root)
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
            super(H6093.AppearanceReply, self)._write__seq(io)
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


    class AppearanceRequest(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.AppearanceRequest, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_bytes(3)
            if not self.selector == b"\x03\x05\x0C":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x05\x0C", self.selector, self._io, u"/types/appearance_request/seq/0")
            self.padding = []
            for i in range(15):
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/appearance_request/seq/1")

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.AppearanceRequest, self)._write__seq(io)
            self._io.write_bytes(self.selector)
            for i in range(len(self.padding)):
                pass
                self._io.write_u1(self.padding[i])



        def _check(self):
            if len(self.selector) != 3:
                raise kaitaistruct.ConsistencyError(u"selector", 3, len(self.selector))
            if not self.selector == b"\x03\x05\x0C":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x05\x0C", self.selector, None, u"/types/appearance_request/seq/0")
            if len(self.padding) != 15:
                raise kaitaistruct.ConsistencyError(u"padding", 15, len(self.padding))
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/appearance_request/seq/1")

            self._dirty = False


    class AppearanceSelector(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.AppearanceSelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/appearance_selector/seq/0")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.AppearanceSelector, self)._write__seq(io)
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
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/appearance_selector/seq/0")

            self._dirty = False


    class AppearanceStart(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.AppearanceStart, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.frame_count = self._io.read_u2le()
            self.final_size = self._io.read_u1()
            self.selector = self._io.read_bytes(2)
            if not self.selector == b"\x03\x05":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x05", self.selector, self._io, u"/types/appearance_start/seq/2")
            self.payload = self._io.read_bytes(12)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.AppearanceStart, self)._write__seq(io)
            self._io.write_u2le(self.frame_count)
            self._io.write_u1(self.final_size)
            self._io.write_bytes(self.selector)
            self._io.write_bytes(self.payload)


        def _check(self):
            if len(self.selector) != 2:
                raise kaitaistruct.ConsistencyError(u"selector", 2, len(self.selector))
            if not self.selector == b"\x03\x05":
                raise kaitaistruct.ValidationNotEqualError(b"\x03\x05", self.selector, None, u"/types/appearance_start/seq/2")
            if len(self.payload) != 12:
                raise kaitaistruct.ConsistencyError(u"payload", 12, len(self.payload))
            self._dirty = False


    class AudioChange(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.AudioChange, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_u1()
            if self.selector == 2:
                pass
                self.volume = self._io.read_s1()

            if self.selector != 2:
                pass
                self.speaker = self._io.read_u1()

            if self.selector != 2:
                pass
                self.track = self._io.read_u1()

            self.remainder = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.selector == 2:
                pass

            if self.selector != 2:
                pass

            if self.selector != 2:
                pass



        def _write__seq(self, io=None):
            super(H6093.AudioChange, self)._write__seq(io)
            self._io.write_u1(self.selector)
            if self.selector == 2:
                pass
                self._io.write_s1(self.volume)

            if self.selector != 2:
                pass
                self._io.write_u1(self.speaker)

            if self.selector != 2:
                pass
                self._io.write_u1(self.track)

            self._io.write_bytes(self.remainder)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"remainder", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.selector == 2:
                pass

            if self.selector != 2:
                pass

            if self.selector != 2:
                pass

            self._dirty = False

        @property
        def bluetooth_speaker(self):
            if hasattr(self, '_m_bluetooth_speaker'):
                return self._m_bluetooth_speaker

            if self.selector != 2:
                pass
                self._m_bluetooth_speaker = self.speaker & 64 != 0

            return getattr(self, '_m_bluetooth_speaker', None)

        def _invalidate_bluetooth_speaker(self):
            del self._m_bluetooth_speaker
        @property
        def local_sound_playback(self):
            if hasattr(self, '_m_local_sound_playback'):
                return self._m_local_sound_playback

            if self.selector != 2:
                pass
                self._m_local_sound_playback = self.speaker & 128 != 0

            return getattr(self, '_m_local_sound_playback', None)

        def _invalidate_local_sound_playback(self):
            del self._m_local_sound_playback

    class BrightnessCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.BrightnessCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, self._io, u"/types/brightness_cmd/seq/0")
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/brightness_cmd/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.BrightnessCmd, self)._write__seq(io)
            self._io.write_u1(self.percent)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.percent <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.percent, None, u"/types/brightness_cmd/seq/0")
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/brightness_cmd/seq/1")

            self._dirty = False


    class BrightnessReply(ReadWriteKaitaiStruct):
        """Only the first byte is the level."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.BrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.percent = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.BrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.percent)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Colour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Colour, self).__init__(_io)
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
            super(H6093.Colour, self)._write__seq(io)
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
            super(H6093.ColourMode, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.mode = KaitaiStream.resolve_enum(H6093.Mode, self._io.read_u1())
            _on = self.mode
            if _on == H6093.Mode.appearance:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6093.NamedModeReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H6093.Mode.diy:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6093.DiyReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H6093.Mode.scene:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6093.SceneReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            elif _on == H6093.Mode.whole_static:
                pass
                self._raw_mode_body = self._io.read_bytes(16)
                _io__raw_mode_body = KaitaiStream(BytesIO(self._raw_mode_body))
                self.mode_body = H6093.WholeStaticReply(_io__raw_mode_body, self, self._root)
                self.mode_body._read()
            else:
                pass
                self.mode_body = self._io.read_bytes(16)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.mode
            if _on == H6093.Mode.appearance:
                pass
                self.mode_body._fetch_instances()
            elif _on == H6093.Mode.diy:
                pass
                self.mode_body._fetch_instances()
            elif _on == H6093.Mode.scene:
                pass
                self.mode_body._fetch_instances()
            elif _on == H6093.Mode.whole_static:
                pass
                self.mode_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.ColourMode, self)._write__seq(io)
            self._io.write_u1(int(self.mode))
            _on = self.mode
            if _on == H6093.Mode.appearance:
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
            elif _on == H6093.Mode.diy:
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
            elif _on == H6093.Mode.scene:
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
            elif _on == H6093.Mode.whole_static:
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
            if _on == H6093.Mode.appearance:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H6093.Mode.diy:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H6093.Mode.scene:
                pass
                if self.mode_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self._root, self.mode_body._root)
                if self.mode_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"mode_body", self, self.mode_body._parent)
            elif _on == H6093.Mode.whole_static:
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
            super(H6093.ColourModeQueryBody, self).__init__(_io)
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
            super(H6093.ColourModeQueryBody, self)._write__seq(io)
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


    class Command(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Command, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = self._io.read_bytes(1)
            if not self.header == b"\x33":
                raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, self._io, u"/types/command/seq/0")
            self.opcode = KaitaiStream.resolve_enum(H6093.CommandOp, self._io.read_u1())
            _on = self.opcode
            if _on == H6093.CommandOp.disconnect_speaker:
                pass
                self.body = H6093.Empty(self._io, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.multi:
                pass
                self.body = H6093.Activation(self._io, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.playback:
                pass
                self.body = H6093.Playback(self._io, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.projection:
                pass
                self.body = H6093.Setting(self._io, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.volume:
                pass
                self.body = H6093.Volume(self._io, self, self._root)
                self.body._read()
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.opcode
            if _on == H6093.CommandOp.disconnect_speaker:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.multi:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.playback:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.projection:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.volume:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6093.Command, self)._write__seq(io)
            self._io.write_bytes(self.header)
            self._io.write_u1(int(self.opcode))
            _on = self.opcode
            if _on == H6093.CommandOp.disconnect_speaker:
                pass
                self.body._write__seq(self._io)
            elif _on == H6093.CommandOp.multi:
                pass
                self.body._write__seq(self._io)
            elif _on == H6093.CommandOp.playback:
                pass
                self.body._write__seq(self._io)
            elif _on == H6093.CommandOp.projection:
                pass
                self.body._write__seq(self._io)
            elif _on == H6093.CommandOp.volume:
                pass
                self.body._write__seq(self._io)
            self._io.write_u1(self.checksum)


        def _check(self):
            if len(self.header) != 1:
                raise kaitaistruct.ConsistencyError(u"header", 1, len(self.header))
            if not self.header == b"\x33":
                raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, None, u"/types/command/seq/0")
            _on = self.opcode
            if _on == H6093.CommandOp.disconnect_speaker:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.multi:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.playback:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.projection:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.volume:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class CommandWrite(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.CommandWrite, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(H6093.CommandOp, self._io.read_u1())
            if not isinstance(self.opcode, H6093.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, self._io, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H6093.CommandOp.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.BrightnessCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.delete_preset:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.DeletePreset(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.disconnect_speaker:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.multi:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.Multi(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.playback:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.Playback(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.PowerCmd(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.projection:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.Setting(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.reorder_presets:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ReorderPresets(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.CommandOp.volume:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.Volume(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.opcode
            if _on == H6093.CommandOp.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.delete_preset:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.disconnect_speaker:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.multi:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.playback:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.power:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.projection:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.reorder_presets:
                pass
                self.body._fetch_instances()
            elif _on == H6093.CommandOp.volume:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.CommandWrite, self)._write__seq(io)
            self._io.write_u1(int(self.opcode))
            _on = self.opcode
            if _on == H6093.CommandOp.brightness:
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
            elif _on == H6093.CommandOp.delete_preset:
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
            elif _on == H6093.CommandOp.disconnect_speaker:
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
            elif _on == H6093.CommandOp.multi:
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
            elif _on == H6093.CommandOp.playback:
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
            elif _on == H6093.CommandOp.power:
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
            elif _on == H6093.CommandOp.projection:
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
            elif _on == H6093.CommandOp.reorder_presets:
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
            elif _on == H6093.CommandOp.volume:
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
            if not isinstance(self.opcode, H6093.CommandOp):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, None, u"/types/command_write/seq/0")
            _on = self.opcode
            if _on == H6093.CommandOp.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.delete_preset:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.disconnect_speaker:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.multi:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.playback:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.projection:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.reorder_presets:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.CommandOp.volume:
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
            super(H6093.DeletePreset, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_code = self._io.read_u2le()
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.DeletePreset, self)._write__seq(io)
            self._io.write_u2le(self.scene_code)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class DeviceInfoReply(ReadWriteKaitaiStruct):
        """Selector 0x02 carries an 8-byte serial; selector 0x03 carries the ASCII hardware version."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.DeviceInfoReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_u1()
            if not  ((self.selector == 2) or (self.selector == 3)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, self._io, u"/types/device_info_reply/seq/0")
            if self.selector == 2:
                pass
                self.serial = self._io.read_bytes(8)

            if self.selector == 3:
                pass
                self.text_bytes = self._io.read_bytes_full()

            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.selector == 2:
                pass

            if self.selector == 3:
                pass



        def _write__seq(self, io=None):
            super(H6093.DeviceInfoReply, self)._write__seq(io)
            self._io.write_u1(self.selector)
            if self.selector == 2:
                pass
                self._io.write_bytes(self.serial)

            if self.selector == 3:
                pass
                self._io.write_bytes(self.text_bytes)
                if not self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"text_bytes", 0, self._io.size() - self._io.pos())

            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not  ((self.selector == 2) or (self.selector == 3)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, None, u"/types/device_info_reply/seq/0")
            if self.selector == 2:
                pass
                if len(self.serial) != 8:
                    raise kaitaistruct.ConsistencyError(u"serial", 8, len(self.serial))

            if self.selector == 3:
                pass

            self._dirty = False


    class DiyReply(ReadWriteKaitaiStruct):
        """The reference reads a signed number. Keep its unsigned wire identity for comparison with outgoing selectors."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.DiyReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.signed_code = self._io.read_s2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.DiyReply, self)._write__seq(io)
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
            super(H6093.DiySelector, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.code = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.DiySelector, self)._write__seq(io)
            self._io.write_u2le(self.code)


        def _check(self):
            self._dirty = False


    class Empty(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Empty, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.padding = []
            for i in range(17):
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/empty/seq/0")

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.Empty, self)._write__seq(io)
            for i in range(len(self.padding)):
                pass
                self._io.write_u1(self.padding[i])



        def _check(self):
            if len(self.padding) != 17:
                raise kaitaistruct.ConsistencyError(u"padding", 17, len(self.padding))
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/empty/seq/0")

            self._dirty = False


    class HardwareQueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.HardwareQueryBody, self).__init__(_io)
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
            super(H6093.HardwareQueryBody, self)._write__seq(io)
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
            super(H6093.LampReportsBrightnessReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.LampReportsBrightnessReply, self)._write__seq(io)
            self._io.write_u1(self.value)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Layer(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Layer, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.movement = self._io.read_u1()
            self.direction = KaitaiStream.resolve_enum(H6093.MovementDirection, self._io.read_u1())
            self.control = KaitaiStream.resolve_enum(H6093.SourceSelection, self._io.read_u1())
            if not isinstance(self.control, H6093.SourceSelection):
                raise kaitaistruct.ValidationNotInEnumError(self.control, self._io, u"/types/layer/seq/2")
            self.coarse = H6093.Source(self._io, self, self._root)
            self.coarse._read()
            if self.control == H6093.SourceSelection.split:
                pass
                self.fine = H6093.Source(self._io, self, self._root)
                self.fine._read()

            self.stars = self._io.read_u1()
            self.brightness = self._io.read_u1()
            self.flicker = self._io.read_u1()
            self.flicker_speed = self._io.read_u1()
            self.moving = self._io.read_u1()
            self.movement_speed = self._io.read_u1()
            self.duration = self._io.read_u2le()
            self.tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.coarse._fetch_instances()
            if self.control == H6093.SourceSelection.split:
                pass
                self.fine._fetch_instances()



        def _write__seq(self, io=None):
            super(H6093.Layer, self)._write__seq(io)
            self._io.write_u1(self.movement)
            self._io.write_u1(int(self.direction))
            self._io.write_u1(int(self.control))
            self.coarse._write__seq(self._io)
            if self.control == H6093.SourceSelection.split:
                pass
                self.fine._write__seq(self._io)

            self._io.write_u1(self.stars)
            self._io.write_u1(self.brightness)
            self._io.write_u1(self.flicker)
            self._io.write_u1(self.flicker_speed)
            self._io.write_u1(self.moving)
            self._io.write_u1(self.movement_speed)
            self._io.write_u2le(self.duration)
            self._io.write_bytes(self.tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.control, H6093.SourceSelection):
                raise kaitaistruct.ValidationNotInEnumError(self.control, None, u"/types/layer/seq/2")
            if self.coarse._root != self._root:
                raise kaitaistruct.ConsistencyError(u"coarse", self._root, self.coarse._root)
            if self.coarse._parent != self:
                raise kaitaistruct.ConsistencyError(u"coarse", self, self.coarse._parent)
            if self.control == H6093.SourceSelection.split:
                pass
                if self.fine._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"fine", self._root, self.fine._root)
                if self.fine._parent != self:
                    raise kaitaistruct.ConsistencyError(u"fine", self, self.fine._parent)

            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = (((9 * 1 + 2) + self.coarse.encoded_size) + (self.fine.encoded_size if self.control == H6093.SourceSelection.split else 0)) + len(self.tail)
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size

    class Multi(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Multi, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.sub = KaitaiStream.resolve_enum(H6093.Mode, self._io.read_u1())
            if not isinstance(self.sub, H6093.Mode):
                raise kaitaistruct.ValidationNotInEnumError(self.sub, self._io, u"/types/multi/seq/0")
            _on = self.sub
            if _on == H6093.Mode.appearance:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6093.AppearanceSelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == H6093.Mode.diy:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6093.DiySelector(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == H6093.Mode.scene:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6093.SceneWithMusic(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            elif _on == H6093.Mode.whole_static:
                pass
                self._raw_sub_body = self._io.read_bytes(16)
                _io__raw_sub_body = KaitaiStream(BytesIO(self._raw_sub_body))
                self.sub_body = H6093.Colour(_io__raw_sub_body, self, self._root)
                self.sub_body._read()
            else:
                pass
                self.sub_body = self._io.read_bytes(16)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.sub
            if _on == H6093.Mode.appearance:
                pass
                self.sub_body._fetch_instances()
            elif _on == H6093.Mode.diy:
                pass
                self.sub_body._fetch_instances()
            elif _on == H6093.Mode.scene:
                pass
                self.sub_body._fetch_instances()
            elif _on == H6093.Mode.whole_static:
                pass
                self.sub_body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.Multi, self)._write__seq(io)
            self._io.write_u1(int(self.sub))
            _on = self.sub
            if _on == H6093.Mode.appearance:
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
            elif _on == H6093.Mode.diy:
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
            elif _on == H6093.Mode.scene:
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
            elif _on == H6093.Mode.whole_static:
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
            if not isinstance(self.sub, H6093.Mode):
                raise kaitaistruct.ValidationNotInEnumError(self.sub, None, u"/types/multi/seq/0")
            _on = self.sub
            if _on == H6093.Mode.appearance:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == H6093.Mode.diy:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == H6093.Mode.scene:
                pass
                if self.sub_body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self._root, self.sub_body._root)
                if self.sub_body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"sub_body", self, self.sub_body._parent)
            elif _on == H6093.Mode.whole_static:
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


    class NamedModeReply(ReadWriteKaitaiStruct):
        """What the lamp shows arrives in the combined reply."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.NamedModeReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.NamedModeReply, self)._write__seq(io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Notify(ReadWriteKaitaiStruct):
        def __init__(self, segment_count, segment_group_size, _io=None, _parent=None, _root=None):
            super(H6093.Notify, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.segment_count = segment_count
            self.segment_group_size = segment_group_size

        def _read(self):
            self.header = KaitaiStream.resolve_enum(framing.Framing.Prefix, self._io.read_u1())
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.bulk)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.header, self._io, u"/types/notify/seq/0")
            _on = self.header
            if _on == framing.Framing.Prefix.bulk:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.AppearanceReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.byte_index_upload:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.UploadAck(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.command:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.AckReply(int(self.header), _io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.StatusReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.report:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.Report(_io__raw_body, self, self._root)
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
            elif _on == framing.Framing.Prefix.report:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.Notify, self)._write__seq(io)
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
                self._io.write_bytes(self.body)
            self._io.write_u1(self.checksum)


        def _check(self):
            if not  ((self.header == framing.Framing.Prefix.query) or (self.header == framing.Framing.Prefix.command) or (self.header == framing.Framing.Prefix.byte_index_upload) or (self.header == framing.Framing.Prefix.report) or (self.header == framing.Framing.Prefix.bulk)) :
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
            elif _on == framing.Framing.Prefix.command:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
                if self.body.protocol != int(self.header):
                    raise kaitaistruct.ConsistencyError(u"body", int(self.header), self.body.protocol)
            elif _on == framing.Framing.Prefix.query:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == framing.Framing.Prefix.report:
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


    class Palette(ReadWriteKaitaiStruct):
        def __init__(self, independent, _io=None, _parent=None, _root=None):
            super(H6093.Palette, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.independent = independent

        def _read(self):
            if self.independent:
                pass
                self.enabled = self._io.read_u1()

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
            if self.independent:
                pass

            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H6093.Palette, self)._write__seq(io)
            if self.independent:
                pass
                self._io.write_u1(self.enabled)

            self._io.write_u1(self.num_colours)
            for i in range(len(self.colours)):
                pass
                self.colours[i]._write__seq(self._io)



        def _check(self):
            if self.independent:
                pass

            if len(self.colours) != self.num_colours:
                raise kaitaistruct.ConsistencyError(u"colours", self.num_colours, len(self.colours))
            for i in range(len(self.colours)):
                pass

            self._dirty = False


    class Playback(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Playback, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.playing = self._io.read_u1()
            if not self.playing <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.playing, self._io, u"/types/playback/seq/0")
            self.track = self._io.read_u1()
            if not self.track >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.track, self._io, u"/types/playback/seq/1")
            if not self.track <= 254:
                raise kaitaistruct.ValidationGreaterThanError(254, self.track, self._io, u"/types/playback/seq/1")
            self.padding = []
            for i in range(15):
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/playback/seq/2")

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.Playback, self)._write__seq(io)
            self._io.write_u1(self.playing)
            self._io.write_u1(self.track)
            for i in range(len(self.padding)):
                pass
                self._io.write_u1(self.padding[i])



        def _check(self):
            if not self.playing <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.playing, None, u"/types/playback/seq/0")
            if not self.track >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.track, None, u"/types/playback/seq/1")
            if not self.track <= 254:
                raise kaitaistruct.ValidationGreaterThanError(254, self.track, None, u"/types/playback/seq/1")
            if len(self.padding) != 15:
                raise kaitaistruct.ConsistencyError(u"padding", 15, len(self.padding))
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/playback/seq/2")

            self._dirty = False


    class PowerCmd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.PowerCmd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.PowerCmd, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            self._dirty = False


    class PowerReply(ReadWriteKaitaiStruct):
        """Only the first byte is power."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.PowerReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.PowerReply, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PresetCountReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.PresetCountReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_scenes = self._io.read_u1()
            self.padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.PresetCountReply, self)._write__seq(io)
            self._io.write_u1(self.num_scenes)
            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class PresetEdit(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.PresetEdit, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.kind = self._io.read_u1()
            if not  ((self.kind == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.kind, self._io, u"/types/preset_edit/seq/0")
            if self.kind == 1:
                pass
                self.scene = H6093.PresetSceneAdd(self._io, self, self._root)
                self.scene._read()

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.kind == 1:
                pass
                self.scene._fetch_instances()



        def _write__seq(self, io=None):
            super(H6093.PresetEdit, self)._write__seq(io)
            self._io.write_u1(self.kind)
            if self.kind == 1:
                pass
                self.scene._write__seq(self._io)



        def _check(self):
            if not  ((self.kind == 1)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.kind, None, u"/types/preset_edit/seq/0")
            if self.kind == 1:
                pass
                if self.scene._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"scene", self._root, self.scene._root)
                if self.scene._parent != self:
                    raise kaitaistruct.ConsistencyError(u"scene", self, self.scene._parent)

            self._dirty = False


    class PresetPageQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.PresetPageQuery, self).__init__(_io)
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
            super(H6093.PresetPageQuery, self)._write__seq(io)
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
            super(H6093.PresetScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_code = self._io.read_u2le()
            self.music_code = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.PresetScene, self)._write__seq(io)
            self._io.write_u2le(self.scene_code)
            self._io.write_u1(self.music_code)


        def _check(self):
            self._dirty = False


    class PresetSceneAdd(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.PresetSceneAdd, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene = H6093.PresetScene(self._io, self, self._root)
            self.scene._read()
            self.subtype = self._io.read_u1()
            if not  ((self.subtype == 5) or (self.subtype == 255)) :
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
            super(H6093.PresetSceneAdd, self)._write__seq(io)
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
            if not  ((self.subtype == 5) or (self.subtype == 255)) :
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
            super(H6093.PresetScenesReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.group = self._io.read_u1()
            self._raw_scenes = []
            self.scenes = []
            for i in range(5):
                self._raw_scenes.append(self._io.read_bytes(3))
                _io__raw_scenes = KaitaiStream(BytesIO(self._raw_scenes[i]))
                _t_scenes = H6093.PresetScene(_io__raw_scenes, self, self._root)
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
            super(H6093.PresetScenesReply, self)._write__seq(io)
            self._io.write_u1(self.group)
            self._raw_scenes = []
            for i in range(len(self.scenes)):
                pass
                _io__raw_scenes = KaitaiStream(BytesIO(bytearray(3)))
                self._io.add_child_stream(_io__raw_scenes)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (3))
                def handler(parent, _io__raw_scenes=_io__raw_scenes, i=i):
                    self._raw_scenes.append(_io__raw_scenes.to_byte_array())
                    if len(self._raw_scenes[i]) != 3:
                        raise kaitaistruct.ConsistencyError(u"raw(scenes)", 3, len(self._raw_scenes[i]))
                    parent.write_bytes(self._raw_scenes[i])
                _io__raw_scenes.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.scenes[i]._write__seq(_io__raw_scenes)

            self._io.write_bytes(self.padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.scenes) != 5:
                raise kaitaistruct.ConsistencyError(u"scenes", 5, len(self.scenes))
            for i in range(len(self.scenes)):
                pass
                if self.scenes[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"scenes", self._root, self.scenes[i]._root)
                if self.scenes[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"scenes", self, self.scenes[i]._parent)

            self._dirty = False


    class ProjectionChange(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.ProjectionChange, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.prefix = self._io.read_u1()
            self.overall = self._io.read_u1()
            self.projection = self._io.read_u1()
            self.remainder = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.ProjectionChange, self)._write__seq(io)
            self._io.write_u1(self.prefix)
            self._io.write_u1(self.overall)
            self._io.write_u1(self.projection)
            self._io.write_bytes(self.remainder)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"remainder", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def is_on(self):
            if hasattr(self, '_m_is_on'):
                return self._m_is_on

            self._m_is_on = self.overall & 1 != 0
            return getattr(self, '_m_is_on', None)

        def _invalidate_is_on(self):
            del self._m_is_on
        @property
        def projection_on(self):
            if hasattr(self, '_m_projection_on'):
                return self._m_projection_on

            self._m_projection_on = self.projection & 1 != 0
            return getattr(self, '_m_projection_on', None)

        def _invalidate_projection_on(self):
            del self._m_projection_on

    class Record(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Record, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u2le()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = H6093.Layer(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(H6093.Record, self)._write__seq(io)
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
        def header_size(self):
            if hasattr(self, '_m_header_size'):
                return self._m_header_size

            self._m_header_size = 2
            return getattr(self, '_m_header_size', None)

        def _invalidate_header_size(self):
            del self._m_header_size

    class ReorderPresets(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.ReorderPresets, self).__init__(_io)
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
            super(H6093.ReorderPresets, self)._write__seq(io)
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
            super(H6093.Report, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.report = KaitaiStream.resolve_enum(H6093.ReportKind, self._io.read_u1())
            if not isinstance(self.report, H6093.ReportKind):
                raise kaitaistruct.ValidationNotInEnumError(self.report, self._io, u"/types/report/seq/0")
            _on = self.report
            if _on == H6093.ReportKind.brightness:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.LampReportsBrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.ReportKind.projection_switches:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ProjectionChange(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.ReportKind.projector_audio:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.AudioChange(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.report
            if _on == H6093.ReportKind.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H6093.ReportKind.projection_switches:
                pass
                self.body._fetch_instances()
            elif _on == H6093.ReportKind.projector_audio:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.Report, self)._write__seq(io)
            self._io.write_u1(int(self.report))
            _on = self.report
            if _on == H6093.ReportKind.brightness:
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
            elif _on == H6093.ReportKind.projection_switches:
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
            elif _on == H6093.ReportKind.projector_audio:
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
            if not isinstance(self.report, H6093.ReportKind):
                raise kaitaistruct.ValidationNotInEnumError(self.report, None, u"/types/report/seq/0")
            _on = self.report
            if _on == H6093.ReportKind.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.ReportKind.projection_switches:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.ReportKind.projector_audio:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class ReportedAppearance(ReadWriteKaitaiStruct):
        """Protocol 1/1 reads signed source settings and only the complete RGB triples present."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.ReportedAppearance, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.stars = self._io.read_s1()
            self.star_brightness = self._io.read_s1()
            self.star_motion = self._io.read_bytes(4)
            self.aurora = self._io.read_s1()
            self.aurora_speed = self._io.read_s1()
            self.brightness = self._io.read_s1()
            self.pattern = self._io.read_s1()
            self.effect_speed = self._io.read_s1()
            self.num_colours = self._io.read_s1()
            self.colours = []
            for i in range((0 if self.num_colours <= 0 else min([self.num_colours, (self._io.size() - self._io.pos()) // 3]))):
                _t_colours = shared_values.SharedValues.Rgb(self._io)
                try:
                    _t_colours._read()
                finally:
                    self.colours.append(_t_colours)

            self.opaque_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.colours)):
                pass
                self.colours[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(H6093.ReportedAppearance, self)._write__seq(io)
            self._io.write_s1(self.stars)
            self._io.write_s1(self.star_brightness)
            self._io.write_bytes(self.star_motion)
            self._io.write_s1(self.aurora)
            self._io.write_s1(self.aurora_speed)
            self._io.write_s1(self.brightness)
            self._io.write_s1(self.pattern)
            self._io.write_s1(self.effect_speed)
            self._io.write_s1(self.num_colours)
            if len(self.colours) != (0 if self.num_colours <= 0 else min([self.num_colours, (self._io.size() - self._io.pos()) // 3])):
                raise kaitaistruct.ConsistencyError(u"colours", (0 if self.num_colours <= 0 else min([self.num_colours, (self._io.size() - self._io.pos()) // 3])), len(self.colours))
            for i in range(len(self.colours)):
                pass
                self.colours[i]._write__seq(self._io)

            self._io.write_bytes(self.opaque_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"opaque_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.star_motion) != 4:
                raise kaitaistruct.ConsistencyError(u"star_motion", 4, len(self.star_motion))
            for i in range(len(self.colours)):
                pass

            self._dirty = False


    class Scene(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Scene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.marker = self._io.read_bytes(1)
            if not self.marker == b"\x48":
                raise kaitaistruct.ValidationNotEqualError(b"\x48", self.marker, self._io, u"/types/scene/seq/0")
            self.num_layers = self._io.read_u1()
            self.layers = []
            for i in range(self.num_layers):
                _t_layers = H6093.Record(self._io, self, self._root)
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
            super(H6093.Scene, self)._write__seq(io)
            self._io.write_bytes(self.marker)
            self._io.write_u1(self.num_layers)
            for i in range(len(self.layers)):
                pass
                self.layers[i]._write__seq(self._io)



        def _check(self):
            if len(self.marker) != 1:
                raise kaitaistruct.ConsistencyError(u"marker", 1, len(self.marker))
            if not self.marker == b"\x48":
                raise kaitaistruct.ValidationNotEqualError(b"\x48", self.marker, None, u"/types/scene/seq/0")
            if len(self.layers) != self.num_layers:
                raise kaitaistruct.ConsistencyError(u"layers", self.num_layers, len(self.layers))
            for i in range(len(self.layers)):
                pass
                if self.layers[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"layers", self._root, self.layers[i]._root)
                if self.layers[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"layers", self, self.layers[i]._parent)

            self._dirty = False

        @property
        def header_size(self):
            if hasattr(self, '_m_header_size'):
                return self._m_header_size

            self._m_header_size = 1 * 2
            return getattr(self, '_m_header_size', None)

        def _invalidate_header_size(self):
            del self._m_header_size

    class SceneReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.SceneReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.scene_id = self._io.read_u2le()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.SceneReply, self)._write__seq(io)
            self._io.write_u2le(self.scene_id)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class SceneWithMusic(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.SceneWithMusic, self).__init__(_io)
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
            super(H6093.SceneWithMusic, self)._write__seq(io)
            self._io.write_u2le(self.code)
            self._io.write_u2le(self.music_code)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Setting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Setting, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.selector = self._io.read_u1()
            if not  ((self.selector == 1) or (self.selector == 2) or (self.selector == 3) or (self.selector == 4) or (self.selector == 6) or (self.selector == 7)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, self._io, u"/types/setting/seq/0")
            self.enabled = self._io.read_u1()
            if not self.enabled <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.enabled, self._io, u"/types/setting/seq/1")
            self.padding = []
            for i in range(15):
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/setting/seq/2")

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.Setting, self)._write__seq(io)
            self._io.write_u1(self.selector)
            self._io.write_u1(self.enabled)
            for i in range(len(self.padding)):
                pass
                self._io.write_u1(self.padding[i])



        def _check(self):
            if not  ((self.selector == 1) or (self.selector == 2) or (self.selector == 3) or (self.selector == 4) or (self.selector == 6) or (self.selector == 7)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.selector, None, u"/types/setting/seq/0")
            if not self.enabled <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.enabled, None, u"/types/setting/seq/1")
            if len(self.padding) != 15:
                raise kaitaistruct.ConsistencyError(u"padding", 15, len(self.padding))
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/setting/seq/2")

            self._dirty = False


    class Source(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Source, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.enabled = self._io.read_u1()
            self.brightness = self._io.read_u1()
            self.pattern = KaitaiStream.resolve_enum(H6093.LightPattern, self._io.read_u1())
            self.speed = self._io.read_u1()
            self.colours = H6093.Palette(False, self._io, self, self._root)
            self.colours._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.colours._fetch_instances()


        def _write__seq(self, io=None):
            super(H6093.Source, self)._write__seq(io)
            self._io.write_u1(self.enabled)
            self._io.write_u1(self.brightness)
            self._io.write_u1(int(self.pattern))
            self._io.write_u1(self.speed)
            self.colours._write__seq(self._io)


        def _check(self):
            if self.colours._root != self._root:
                raise kaitaistruct.ConsistencyError(u"colours", self._root, self.colours._root)
            if self.colours._parent != self:
                raise kaitaistruct.ConsistencyError(u"colours", self, self.colours._parent)
            if self.colours.independent != False:
                raise kaitaistruct.ConsistencyError(u"colours", False, self.colours.independent)
            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = 5 * 1 + self.colours.num_colours * 3
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size

    class Status(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Status, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.flags = self._io.read_u1()
            self.brightness = self._io.read_u1()
            self.speaker = self._io.read_u1()
            self.track = self._io.read_u1()
            self.volume = self._io.read_u1()
            self.remainder = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.Status, self)._write__seq(io)
            self._io.write_u1(self.flags)
            self._io.write_u1(self.brightness)
            self._io.write_u1(self.speaker)
            self._io.write_u1(self.track)
            self._io.write_u1(self.volume)
            self._io.write_bytes(self.remainder)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"remainder", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False

        @property
        def bluetooth_speaker(self):
            if hasattr(self, '_m_bluetooth_speaker'):
                return self._m_bluetooth_speaker

            self._m_bluetooth_speaker = self.speaker & 64 != 0
            return getattr(self, '_m_bluetooth_speaker', None)

        def _invalidate_bluetooth_speaker(self):
            del self._m_bluetooth_speaker
        @property
        def dreamview_laser(self):
            if hasattr(self, '_m_dreamview_laser'):
                return self._m_dreamview_laser

            self._m_dreamview_laser = self.flags & 2 != 0
            return getattr(self, '_m_dreamview_laser', None)

        def _invalidate_dreamview_laser(self):
            del self._m_dreamview_laser
        @property
        def local_sound_enabled(self):
            if hasattr(self, '_m_local_sound_enabled'):
                return self._m_local_sound_enabled

            self._m_local_sound_enabled = self.flags & 4 != 0
            return getattr(self, '_m_local_sound_enabled', None)

        def _invalidate_local_sound_enabled(self):
            del self._m_local_sound_enabled
        @property
        def local_sound_playback(self):
            if hasattr(self, '_m_local_sound_playback'):
                return self._m_local_sound_playback

            self._m_local_sound_playback = self.speaker & 128 != 0
            return getattr(self, '_m_local_sound_playback', None)

        def _invalidate_local_sound_playback(self):
            del self._m_local_sound_playback
        @property
        def pairing_prompt(self):
            if hasattr(self, '_m_pairing_prompt'):
                return self._m_pairing_prompt

            self._m_pairing_prompt = self.flags & 8 != 0
            return getattr(self, '_m_pairing_prompt', None)

        def _invalidate_pairing_prompt(self):
            del self._m_pairing_prompt
        @property
        def projection_on(self):
            if hasattr(self, '_m_projection_on'):
                return self._m_projection_on

            self._m_projection_on = self.flags & 64 != 0
            return getattr(self, '_m_projection_on', None)

        def _invalidate_projection_on(self):
            del self._m_projection_on
        @property
        def projector_pairing(self):
            if hasattr(self, '_m_projector_pairing'):
                return self._m_projector_pairing

            self._m_projector_pairing = self.flags & 16 != 0
            return getattr(self, '_m_projector_pairing', None)

        def _invalidate_projector_pairing(self):
            del self._m_projector_pairing
        @property
        def quiet_start(self):
            if hasattr(self, '_m_quiet_start'):
                return self._m_quiet_start

            self._m_quiet_start = self.flags & 32 != 0
            return getattr(self, '_m_quiet_start', None)

        def _invalidate_quiet_start(self):
            del self._m_quiet_start

    class StatusQuery(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.StatusQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(H6093.Domain, self._io.read_u1())
            if not  ((self.domain == H6093.Domain.power) or (self.domain == H6093.Domain.parts) or (self.domain == H6093.Domain.brightness) or (self.domain == H6093.Domain.colour_mode) or (self.domain == H6093.Domain.firmware) or (self.domain == H6093.Domain.hardware) or (self.domain == H6093.Domain.preset_count) or (self.domain == H6093.Domain.preset_scenes)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == H6093.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ColourModeQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.HardwareQueryBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.parts:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.preset_count:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ZeroBody(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.preset_scenes:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.PresetPageQuery(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == H6093.Domain.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.firmware:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.hardware:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.parts:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.preset_count:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.preset_scenes:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.StatusQuery, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            _on = self.domain
            if _on == H6093.Domain.brightness:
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
            elif _on == H6093.Domain.colour_mode:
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
            elif _on == H6093.Domain.firmware:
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
            elif _on == H6093.Domain.hardware:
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
            elif _on == H6093.Domain.parts:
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
            elif _on == H6093.Domain.power:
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
            elif _on == H6093.Domain.preset_count:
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
            elif _on == H6093.Domain.preset_scenes:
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
            if not  ((self.domain == H6093.Domain.power) or (self.domain == H6093.Domain.parts) or (self.domain == H6093.Domain.brightness) or (self.domain == H6093.Domain.colour_mode) or (self.domain == H6093.Domain.firmware) or (self.domain == H6093.Domain.hardware) or (self.domain == H6093.Domain.preset_count) or (self.domain == H6093.Domain.preset_scenes)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_query/seq/0")
            _on = self.domain
            if _on == H6093.Domain.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.colour_mode:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.firmware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.hardware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.parts:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.preset_count:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.preset_scenes:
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
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.StatusReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.domain = KaitaiStream.resolve_enum(H6093.Domain, self._io.read_u1())
            if not  ((self.domain == H6093.Domain.power) or (self.domain == H6093.Domain.parts) or (self.domain == H6093.Domain.brightness) or (self.domain == H6093.Domain.colour_mode) or (self.domain == H6093.Domain.firmware) or (self.domain == H6093.Domain.hardware) or (self.domain == H6093.Domain.preset_count) or (self.domain == H6093.Domain.preset_scenes)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, self._io, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == H6093.Domain.brightness:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.BrightnessReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.colour_mode:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.ColourMode(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.firmware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.VersionReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.hardware:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.DeviceInfoReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.parts:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.Status(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.power:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.PowerReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.preset_count:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.PresetCountReply(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == H6093.Domain.preset_scenes:
                pass
                self._raw_body = self._io.read_bytes(17)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.PresetScenesReply(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(17)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.domain
            if _on == H6093.Domain.brightness:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.colour_mode:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.firmware:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.hardware:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.parts:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.power:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.preset_count:
                pass
                self.body._fetch_instances()
            elif _on == H6093.Domain.preset_scenes:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.StatusReply, self)._write__seq(io)
            self._io.write_u1(int(self.domain))
            _on = self.domain
            if _on == H6093.Domain.brightness:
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
            elif _on == H6093.Domain.colour_mode:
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
            elif _on == H6093.Domain.firmware:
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
            elif _on == H6093.Domain.hardware:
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
            elif _on == H6093.Domain.parts:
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
            elif _on == H6093.Domain.power:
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
            elif _on == H6093.Domain.preset_count:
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
            elif _on == H6093.Domain.preset_scenes:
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
            if not  ((self.domain == H6093.Domain.power) or (self.domain == H6093.Domain.parts) or (self.domain == H6093.Domain.brightness) or (self.domain == H6093.Domain.colour_mode) or (self.domain == H6093.Domain.firmware) or (self.domain == H6093.Domain.hardware) or (self.domain == H6093.Domain.preset_count) or (self.domain == H6093.Domain.preset_scenes)) :
                raise kaitaistruct.ValidationNotAnyOfError(self.domain, None, u"/types/status_reply/seq/0")
            _on = self.domain
            if _on == H6093.Domain.brightness:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.colour_mode:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.firmware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.hardware:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.parts:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.power:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.preset_count:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == H6093.Domain.preset_scenes:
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


    class UploadAck(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.UploadAck, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.opcode = KaitaiStream.resolve_enum(H6093.UploadKind, self._io.read_u1())
            if not isinstance(self.opcode, H6093.UploadKind):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, self._io, u"/types/upload_ack/seq/0")
            if self.opcode == H6093.UploadKind.appearance:
                pass
                self.appearance_prefix = self._io.read_u1()

            self.status = self._io.read_u1()
            self.tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.opcode == H6093.UploadKind.appearance:
                pass



        def _write__seq(self, io=None):
            super(H6093.UploadAck, self)._write__seq(io)
            self._io.write_u1(int(self.opcode))
            if self.opcode == H6093.UploadKind.appearance:
                pass
                self._io.write_u1(self.appearance_prefix)

            self._io.write_u1(self.status)
            self._io.write_bytes(self.tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not isinstance(self.opcode, H6093.UploadKind):
                raise kaitaistruct.ValidationNotInEnumError(self.opcode, None, u"/types/upload_ack/seq/0")
            if self.opcode == H6093.UploadKind.appearance:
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
        def template_success(self):
            if hasattr(self, '_m_template_success'):
                return self._m_template_success

            if self.opcode == H6093.UploadKind.scene:
                pass
                self._m_template_success = KaitaiStream.byte_array_index(self.tail, 0) == 0

            return getattr(self, '_m_template_success', None)

        def _invalidate_template_success(self):
            del self._m_template_success

    class UploadBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.UploadBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = upload.Upload.Header(self._io)
            self.header._read()
            self.subtype = KaitaiStream.resolve_enum(H6093.UploadKind, self._io.read_u1())
            if not isinstance(self.subtype, H6093.UploadKind):
                raise kaitaistruct.ValidationNotInEnumError(self.subtype, self._io, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == H6093.UploadKind.presets:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.PresetEdit(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            _on = self.subtype
            if _on == H6093.UploadKind.presets:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(H6093.UploadBody, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_u1(int(self.subtype))
            _on = self.subtype
            if _on == H6093.UploadKind.presets:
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
            if not isinstance(self.subtype, H6093.UploadKind):
                raise kaitaistruct.ValidationNotInEnumError(self.subtype, None, u"/types/upload_body/seq/1")
            _on = self.subtype
            if _on == H6093.UploadKind.presets:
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
            super(H6093.VersionReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.text_bytes = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(H6093.VersionReply, self)._write__seq(io)
            self._io.write_bytes(self.text_bytes)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"text_bytes", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Volume(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Volume, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.level = self._io.read_u1()
            if not self.level <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.level, self._io, u"/types/volume/seq/0")
            self.padding = []
            for i in range(16):
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/volume/seq/1")

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(H6093.Volume, self)._write__seq(io)
            self._io.write_u1(self.level)
            for i in range(len(self.padding)):
                pass
                self._io.write_u1(self.padding[i])



        def _check(self):
            if not self.level <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.level, None, u"/types/volume/seq/0")
            if len(self.padding) != 16:
                raise kaitaistruct.ConsistencyError(u"padding", 16, len(self.padding))
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/volume/seq/1")

            self._dirty = False


    class WholeStaticReply(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.WholeStaticReply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rgb = shared_values.SharedValues.Rgb(self._io)
            self.rgb._read()
            self.kelvin = self._io.read_u2be()
            self.companion = shared_values.SharedValues.Rgb(self._io)
            self.companion._read()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.rgb._fetch_instances()
            self.companion._fetch_instances()


        def _write__seq(self, io=None):
            super(H6093.WholeStaticReply, self)._write__seq(io)
            self.rgb._write__seq(self._io)
            self._io.write_u2be(self.kelvin)
            self.companion._write__seq(self._io)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class Write(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(H6093.Write, self).__init__(_io)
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
                self.body = H6093.AppearanceRequest(_io__raw_body, self, self._root)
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
                self.body = H6093.CommandWrite(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == framing.Framing.Prefix.query:
                pass
                self._raw_body = self._io.read_bytes(18)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = H6093.StatusQuery(_io__raw_body, self, self._root)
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
            super(H6093.Write, self)._write__seq(io)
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
            super(H6093.ZeroBody, self).__init__(_io)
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
            super(H6093.ZeroBody, self)._write__seq(io)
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




H6093.Colour.unknown_tail = bytes(8)
H6093.HardwareQueryBody.selector = b'\x03'
H6093.AppearanceRequest.selector = b'\x03\x05\x0c'
H6093.AppearanceQuery.header = b'\xac'
H6093.AppearanceStart.selector = b'\x03\x05'
H6093.Scene.marker = b'H'
H6093.Command.header = b'3'
