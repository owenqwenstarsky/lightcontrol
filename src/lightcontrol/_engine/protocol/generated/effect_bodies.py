# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import selectors
from . import shared_values
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class EffectBodies(ReadWriteKaitaiStruct):
    """Bodies carried by an A3 upload after its header and subtype byte. Importing this
    block grants nothing; each SKU schema maps upload subtypes to the bodies it accepts.
    """

    class DestinationPolicy(IntEnum):
        fixed = 0
        numbered = 1
        unrestricted = 2

    class DiyDestination(IntEnum):
        fixed = 254

    class DiyFamily(IntEnum):
        strike = 140
        combined = 255

    class MusicStartPoint(IntEnum):
        up = 0
        out = 1
        down = 2

    class PaintEffect(IntEnum):
        cycle = 2
        clockwise = 9
        counter_clockwise = 10
        twinkle = 15
        gradient = 19
        breathe = 20

    class UploadSubtype(IntEnum):
        palette_scene = 1
        layered_effect = 2
        paint_diy = 3
        palette_diy = 4
        graffiti_scene = 7
        compose_scene = 10
        lamp_presets = 11
        music_body = 65
        curtain_picture = 83
        curtain_animation = 84
        section_palette = 86
        native_layers = 88
        ripple_scene = 90
        grouped_effect = 98
        scene_group = 164
    def __init__(self, _io=None, _parent=None, _root=None):
        super(EffectBodies, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(EffectBodies, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class BloomTail(ReadWriteKaitaiStruct):
        """Bloom tail; explicit styles set both speeds. Variable no-rhythm speed is reconstructed."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.BloomTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.no_rhythm_speed = self._io.read_u1()
            self.rhythm_speed = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(EffectBodies.BloomTail, self)._write__seq(io)
            self._io.write_u1(self.no_rhythm_speed)
            self._io.write_u1(self.rhythm_speed)


        def _check(self):
            self._dirty = False


    class CombinedDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.CombinedDiy, self).__init__(_io)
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
            self.palette = EffectBodies.DiyPalette(_io__raw_palette, self, self._root)
            self.palette._read()
            self.seqlen = self._io.read_u1()
            _ = self.seqlen
            if not _ % 2 == 0:
                raise kaitaistruct.ValidationExprError(self.seqlen, self._io, u"/types/combined_diy/seq/4")
            self.pairs = []
            for i in range(self.seqlen // 2):
                _t_pairs = EffectBodies.FamilyVariant(self._io, self, self._root)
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
            super(EffectBodies.CombinedDiy, self)._write__seq(io)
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


    class ComposeScene(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.ComposeScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.marker = self._io.read_bytes(1)
            if not self.marker == b"\x0A":
                raise kaitaistruct.ValidationNotEqualError(b"\x0A", self.marker, self._io, u"/types/compose_scene/seq/0")
            self._raw_body = self._io.read_bytes_full()
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = EffectBodies.LayeredEffect(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(EffectBodies.ComposeScene, self)._write__seq(io)
            self._io.write_bytes(self.marker)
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
            if len(self.marker) != 1:
                raise kaitaistruct.ConsistencyError(u"marker", 1, len(self.marker))
            if not self.marker == b"\x0A":
                raise kaitaistruct.ValidationNotEqualError(b"\x0A", self.marker, None, u"/types/compose_scene/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class DayAndNightTail(ReadWriteKaitaiStruct):
        """Day and Night tail; piece count is not logical segment count."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.DayAndNightTail, self).__init__(_io)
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
            super(EffectBodies.DayAndNightTail, self)._write__seq(io)
            self._io.write_u1(self.piece_count)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.gradient)


        def _check(self):
            self._dirty = False


    class DiyPalette(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.DiyPalette, self).__init__(_io)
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
            super(EffectBodies.DiyPalette, self)._write__seq(io)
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


    class EarlyPalette(ReadWriteKaitaiStruct):
        def __init__(self, allowed, _io=None, _parent=None, _root=None):
            super(EffectBodies.EarlyPalette, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.allowed = allowed

        def _read(self):
            self.destination = self._io.read_u1()
            _ = self.destination
            if not  ((_ == int(EffectBodies.DiyDestination.fixed)) or (self.allowed == EffectBodies.DestinationPolicy.unrestricted) or ( ((self.allowed == EffectBodies.DestinationPolicy.numbered) and (_ >= 1) and (_ <= 240)) )) :
                raise kaitaistruct.ValidationExprError(self.destination, self._io, u"/types/early_palette/seq/0")
            self.body = EffectBodies.PaletteDiy(self._io, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(EffectBodies.EarlyPalette, self)._write__seq(io)
            self._io.write_u1(self.destination)
            self.body._write__seq(self._io)


        def _check(self):
            _ = self.destination
            if not  ((_ == int(EffectBodies.DiyDestination.fixed)) or (self.allowed == EffectBodies.DestinationPolicy.unrestricted) or ( ((self.allowed == EffectBodies.DestinationPolicy.numbered) and (_ >= 1) and (_ <= 240)) )) :
                raise kaitaistruct.ValidationExprError(self.destination, None, u"/types/early_palette/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class EnergeticTail(ReadWriteKaitaiStruct):
        """The fixed colour is truncated to the low byte of its packed RGB value."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.EnergeticTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.fixed_colour = self._io.read_u1()
            self.colour_low_byte = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(EffectBodies.EnergeticTail, self)._write__seq(io)
            self._io.write_u1(self.fixed_colour)
            self._io.write_u1(self.colour_low_byte)


        def _check(self):
            self._dirty = False


    class FamilyVariant(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.FamilyVariant, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = self._io.read_u1()
            self.variant = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(EffectBodies.FamilyVariant, self)._write__seq(io)
            self._io.write_u1(self.family)
            self._io.write_u1(self.variant)


        def _check(self):
            self._dirty = False


    class FountainTail(ReadWriteKaitaiStruct):
        """Fountain tail: start point, piece length (reconstructed), piece count and speed."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.FountainTail, self).__init__(_io)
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
            super(EffectBodies.FountainTail, self)._write__seq(io)
            self._io.write_u1(self.start_point)
            self._io.write_u1(self.piece_len)
            self._io.write_u1(self.piece_num)
            self._io.write_u1(self.speed)


        def _check(self):
            self._dirty = False


    class GraffitiScene(ReadWriteKaitaiStruct):
        """Type-3 catalogue scene, including the two bytes omitted from its upload."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.GraffitiScene, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self._raw_header = self._io.read_bytes(2)
            _io__raw_header = KaitaiStream(BytesIO(self._raw_header))
            self.header = EffectBodies.GraffitiSceneHeader(_io__raw_header, self, self._root)
            self.header._read()
            self._raw_body = self._io.read_bytes_full()
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = EffectBodies.GraffitiSceneBody(_io__raw_body, self, self._root)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(EffectBodies.GraffitiScene, self)._write__seq(io)
            _io__raw_header = KaitaiStream(BytesIO(bytearray(2)))
            self._io.add_child_stream(_io__raw_header)
            _pos2 = self._io.pos()
            self._io.seek(self._io.pos() + (2))
            def handler(parent, _io__raw_header=_io__raw_header):
                self._raw_header = _io__raw_header.to_byte_array()
                if len(self._raw_header) != 2:
                    raise kaitaistruct.ConsistencyError(u"raw(header)", 2, len(self._raw_header))
                parent.write_bytes(self._raw_header)
            _io__raw_header.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
            self.header._write__seq(_io__raw_header)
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
            if self.header._root != self._root:
                raise kaitaistruct.ConsistencyError(u"header", self._root, self.header._root)
            if self.header._parent != self:
                raise kaitaistruct.ConsistencyError(u"header", self, self.header._parent)
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class GraffitiSceneBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.GraffitiSceneBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.unknown_header = self._io.read_bytes(6)
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = EffectBodies.GraffitiSceneRecord(self._io, self, self._root)
                try:
                    _t_records._read()
                finally:
                    self.records.append(_t_records)

            self.trailing = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.records)):
                pass
                self.records[i]._fetch_instances()



        def _write__seq(self, io=None):
            super(EffectBodies.GraffitiSceneBody, self)._write__seq(io)
            self._io.write_bytes(self.unknown_header)
            self._io.write_u1(self.num_records)
            for i in range(len(self.records)):
                pass
                self.records[i]._write__seq(self._io)

            self._io.write_bytes(self.trailing)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"trailing", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.unknown_header) != 6:
                raise kaitaistruct.ConsistencyError(u"unknown_header", 6, len(self.unknown_header))
            if len(self.records) != self.num_records:
                raise kaitaistruct.ConsistencyError(u"records", self.num_records, len(self.records))
            for i in range(len(self.records)):
                pass
                if self.records[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"records", self._root, self.records[i]._root)
                if self.records[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(u"records", self, self.records[i]._parent)

            self._dirty = False


    class GraffitiSceneHeader(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.GraffitiSceneHeader, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.version = self._io.read_u1()
            if not self.version == 1:
                raise kaitaistruct.ValidationNotEqualError(1, self.version, self._io, u"/types/graffiti_scene_header/seq/0")
            self.unknown = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(EffectBodies.GraffitiSceneHeader, self)._write__seq(io)
            self._io.write_u1(self.version)
            self._io.write_u1(self.unknown)


        def _check(self):
            if not self.version == 1:
                raise kaitaistruct.ValidationNotEqualError(1, self.version, None, u"/types/graffiti_scene_header/seq/0")
            self._dirty = False


    class GraffitiSceneRecord(ReadWriteKaitaiStruct):
        """The reference checks each record's length byte but does not check the end of the final record. Keep the remaining bytes when its length overruns.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.GraffitiSceneRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_data = self._io.read_u1()
            self.data = self._io.read_bytes((self.len_data + 3 if self.len_data + 3 < self._io.size() - self._io.pos() else self._io.size() - self._io.pos()))
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(EffectBodies.GraffitiSceneRecord, self)._write__seq(io)
            self._io.write_u1(self.len_data)
            if len(self.data) != (self.len_data + 3 if self.len_data + 3 < self._io.size() - self._io.pos() else self._io.size() - self._io.pos()):
                raise kaitaistruct.ConsistencyError(u"data", (self.len_data + 3 if self.len_data + 3 < self._io.size() - self._io.pos() else self._io.size() - self._io.pos()), len(self.data))
            self._io.write_bytes(self.data)


        def _check(self):
            self._dirty = False


    class HoppingTail(ReadWriteKaitaiStruct):
        """Hopping tail: background RGB, relative brightness, speed and piece bounds (speed and piece ranges reconstructed)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.HoppingTail, self).__init__(_io)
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
            super(EffectBodies.HoppingTail, self)._write__seq(io)
            self.background._write__seq(self._io)
            self._io.write_u1(self.rel_brightness)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.piece_length_min)
            self._io.write_u1(self.piece_length_max)
            self._io.write_u1(self.piece_count_min)
            self._io.write_u1(self.piece_count_max)


        def _check(self):
            self._dirty = False


    class LayerRecord(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.LayerRecord, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.len_body = self._io.read_u1()
            self._raw_body = self._io.read_bytes(self.len_body)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = shared_values.SharedValues.EffectLayer(_io__raw_body)
            self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(EffectBodies.LayerRecord, self)._write__seq(io)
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
            self._dirty = False

        @property
        def encoded_size(self):
            if hasattr(self, '_m_encoded_size'):
                return self._m_encoded_size

            self._m_encoded_size = 1 + self.len_body
            return getattr(self, '_m_encoded_size', None)

        def _invalidate_encoded_size(self):
            del self._m_encoded_size

    class LayeredEffect(ReadWriteKaitaiStruct):
        """Layer-record container used by type-2 catalogue scenes and by Workshop uploads. Both use upload subtype 2.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.LayeredEffect, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_records = self._io.read_u1()
            self.records = []
            for i in range(self.num_records):
                _t_records = EffectBodies.LayerRecord(self._io, self, self._root)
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
            super(EffectBodies.LayeredEffect, self)._write__seq(io)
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

    class MusicBody(ReadWriteKaitaiStruct):
        """Music companion body (upload subtype 0x41). Preset bytes and the palette-relative layout are evidenced; the per-mode tail field names are reconstructed. A structurally valid alternative palette or tail does not qualify model-specific bounds, defaults, style, companion values or physical IC geometry.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.MusicBody, self).__init__(_io)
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
                self.tail = EffectBodies.BloomTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.day_and_night:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.DayAndNightTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.energetic:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.EnergeticTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.fountain:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.FountainTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.hopping:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.HoppingTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.piano_keys_alternate:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.PianoKeysTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.separation:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.SeparationTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.shiny:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.ShinyTail(_io__raw_tail, self, self._root)
                self.tail._read()
            elif _on == selectors.Selectors.MusicMode.sprawl:
                pass
                self._raw_tail = self._io.read_bytes(self.tail_len)
                _io__raw_tail = KaitaiStream(BytesIO(self._raw_tail))
                self.tail = EffectBodies.SprawlTail(_io__raw_tail, self, self._root)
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
            super(EffectBodies.MusicBody, self)._write__seq(io)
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

    class PaintDiy(ReadWriteKaitaiStruct):
        """Painted DIY body (upload subtype 3)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.PaintDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.effect = KaitaiStream.resolve_enum(EffectBodies.PaintEffect, self._io.read_u1())
            self.speed = self._io.read_u1()
            self.brightness = self._io.read_u1()
            self.background = shared_values.SharedValues.Rgb(self._io)
            self.background._read()
            self.num_groups = self._io.read_u1()
            self.groups = []
            for i in range(self.num_groups):
                _t_groups = EffectBodies.PaintGroup(self._io, self, self._root)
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
            super(EffectBodies.PaintDiy, self)._write__seq(io)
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
            super(EffectBodies.PaintGroup, self).__init__(_io)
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
            super(EffectBodies.PaintGroup, self)._write__seq(io)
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
            super(EffectBodies.PaletteDiy, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.family = KaitaiStream.resolve_enum(EffectBodies.DiyFamily, self._io.read_u1())
            _on = self.family
            if _on == EffectBodies.DiyFamily.combined:
                pass
                self.body = EffectBodies.CombinedDiy(self._io, self, self._root)
                self.body._read()
            else:
                pass
                self.body = EffectBodies.SingleDiy(self._io, self, self._root)
                self.body._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.family
            if _on == EffectBodies.DiyFamily.combined:
                pass
                self.body._fetch_instances()
            else:
                pass
                self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(EffectBodies.PaletteDiy, self)._write__seq(io)
            self._io.write_u1(int(self.family))
            _on = self.family
            if _on == EffectBodies.DiyFamily.combined:
                pass
                self.body._write__seq(self._io)
            else:
                pass
                self.body._write__seq(self._io)


        def _check(self):
            _on = self.family
            if _on == EffectBodies.DiyFamily.combined:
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
            super(EffectBodies.PaletteScene, self).__init__(_io)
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
                    _t_steps = EffectBodies.PaletteStep(self._io, self, self._root)
                    try:
                        _t_steps._read()
                    finally:
                        self.steps.append(_t_steps)
                elif _on == 1:
                    pass
                    _t_steps = EffectBodies.PaletteStepInlineColour(self._io, self, self._root)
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
            super(EffectBodies.PaletteScene, self)._write__seq(io)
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
            super(EffectBodies.PaletteStep, self).__init__(_io)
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
            super(EffectBodies.PaletteStep, self)._write__seq(io)
            self.colour._write__seq(self._io)
            self._io.write_u2le(self.value)


        def _check(self):
            self._dirty = False


    class PaletteStepInlineColour(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.PaletteStepInlineColour, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.param = EffectBodies.PaletteStep(self._io, self, self._root)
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
            super(EffectBodies.PaletteStepInlineColour, self)._write__seq(io)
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


    class PianoKeysTail(ReadWriteKaitaiStruct):
        """Piano Keys tail; off_maximum = max(off_minimum, key_count / 2). Speed and off-minimum are reconstructed."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.PianoKeysTail, self).__init__(_io)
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
            super(EffectBodies.PianoKeysTail, self)._write__seq(io)
            self._io.write_u1(self.gradient)
            self._io.write_u1(self.key_count)
            self._io.write_u1(self.speed)
            self._io.write_u1(self.off_minimum)
            self._io.write_u1(self.off_maximum)


        def _check(self):
            self._dirty = False


    class RippleCatalogue(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.RippleCatalogue, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.marker = self._io.read_bytes(1)
            if not self.marker == b"\x51":
                raise kaitaistruct.ValidationNotEqualError(b"\x51", self.marker, self._io, u"/types/ripple_catalogue/seq/0")
            self.len_side = self._io.read_u2be()
            self._raw_side = self._io.read_bytes(self.len_side)
            _io__raw_side = KaitaiStream(BytesIO(self._raw_side))
            self.side = EffectBodies.ComposeScene(_io__raw_side, self, self._root)
            self.side._read()
            self.len_top = self._io.read_u2be()
            self.top = self._io.read_bytes(self.len_top)
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.side._fetch_instances()


        def _write__seq(self, io=None):
            super(EffectBodies.RippleCatalogue, self)._write__seq(io)
            self._io.write_bytes(self.marker)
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
            self._io.write_bytes(self.top)


        def _check(self):
            if len(self.marker) != 1:
                raise kaitaistruct.ConsistencyError(u"marker", 1, len(self.marker))
            if not self.marker == b"\x51":
                raise kaitaistruct.ValidationNotEqualError(b"\x51", self.marker, None, u"/types/ripple_catalogue/seq/0")
            if self.side._root != self._root:
                raise kaitaistruct.ConsistencyError(u"side", self._root, self.side._root)
            if self.side._parent != self:
                raise kaitaistruct.ConsistencyError(u"side", self, self.side._parent)
            if len(self.top) != self.len_top:
                raise kaitaistruct.ConsistencyError(u"top", self.len_top, len(self.top))
            self._dirty = False


    class SeparationTail(ReadWriteKaitaiStruct):
        """Separation tail; gradient speed depends on physical IC count."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.SeparationTail, self).__init__(_io)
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
            super(EffectBodies.SeparationTail, self)._write__seq(io)
            self._io.write_u1(self.point)
            self._io.write_u1(self.gradient)
            self._io.write_u1(self.speed)


        def _check(self):
            self._dirty = False


    class ShinyTail(ReadWriteKaitaiStruct):
        """Shiny tail: minimum brightness, maximum brightness and speed (speed reconstructed)."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.ShinyTail, self).__init__(_io)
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
            super(EffectBodies.ShinyTail, self)._write__seq(io)
            self._io.write_u1(self.minimum_brightness)
            self._io.write_u1(self.maximum_brightness)
            self._io.write_u1(self.speed)


        def _check(self):
            self._dirty = False


    class SingleDiy(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.SingleDiy, self).__init__(_io)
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
            self.palette = EffectBodies.DiyPalette(_io__raw_palette, self, self._root)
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
            super(EffectBodies.SingleDiy, self)._write__seq(io)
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


    class SprawlTail(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EffectBodies.SprawlTail, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.start_point = KaitaiStream.resolve_enum(EffectBodies.MusicStartPoint, self._io.read_u1())
            if not isinstance(self.start_point, EffectBodies.MusicStartPoint):
                raise kaitaistruct.ValidationNotInEnumError(self.start_point, self._io, u"/types/sprawl_tail/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(EffectBodies.SprawlTail, self)._write__seq(io)
            self._io.write_u1(int(self.start_point))


        def _check(self):
            if not isinstance(self.start_point, EffectBodies.MusicStartPoint):
                raise kaitaistruct.ValidationNotInEnumError(self.start_point, None, u"/types/sprawl_tail/seq/0")
            self._dirty = False




EffectBodies.RippleCatalogue.marker = b'Q'
EffectBodies.ComposeScene.marker = b'\n'
EffectBodies.MusicBody.layouts = {
    selectors.Selectors.MusicMode.energetic: (EffectBodies.EnergeticTail, {'fixed_colour': int, 'colour_low_byte': int}, 2),
    selectors.Selectors.MusicMode.bloom: (EffectBodies.BloomTail, {'no_rhythm_speed': int, 'rhythm_speed': int}, 2),
    selectors.Selectors.MusicMode.shiny: (EffectBodies.ShinyTail, {'minimum_brightness': int, 'maximum_brightness': int, 'speed': int}, 3),
    selectors.Selectors.MusicMode.separation: (EffectBodies.SeparationTail, {'point': int, 'gradient': int, 'speed': int}, 3),
    selectors.Selectors.MusicMode.hopping: (EffectBodies.HoppingTail, {'background': tuple, 'rel_brightness': int, 'speed': int, 'piece_length_min': int, 'piece_length_max': int, 'piece_count_min': int, 'piece_count_max': int}, 6 + 1 * shared_values.SharedValues().rgb_size),
    selectors.Selectors.MusicMode.piano_keys: (EffectBodies.PianoKeysTail, {'gradient': int, 'key_count': int, 'speed': int, 'off_minimum': int, 'off_maximum': int}, 5),
    selectors.Selectors.MusicMode.piano_keys_alternate: (EffectBodies.PianoKeysTail, {'gradient': int, 'key_count': int, 'speed': int, 'off_minimum': int, 'off_maximum': int}, 5),
    selectors.Selectors.MusicMode.fountain: (EffectBodies.FountainTail, {'start_point': int, 'piece_len': int, 'piece_num': int, 'speed': int}, 4),
    selectors.Selectors.MusicMode.day_and_night: (EffectBodies.DayAndNightTail, {'piece_count': int, 'speed': int, 'gradient': int}, 3),
    selectors.Selectors.MusicMode.sprawl: (EffectBodies.SprawlTail, {'start_point': EffectBodies.MusicStartPoint}, 1),
}
