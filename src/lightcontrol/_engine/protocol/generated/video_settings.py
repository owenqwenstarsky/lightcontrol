# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class VideoSettings(ReadWriteKaitaiStruct):
    """20-byte command frames that set how a camera lamp renders the screen, beside the
    video mode selector, and the bodies of the queries and replies that read them. The
    final byte is the XOR of bytes 0 through 18. This root is the shape the writer
    builds; each SKU schema declares what it accepts.
    """

    class BlankScreenDetection(IntEnum):
        low_brightness = 1
        same_tone = 2

    class CommandOp(IntEnum):
        display_setting = 169
        relative_brightness = 174

    class DisplaySettingId(IntEnum):
        white_balance = 0
        video_sensitivity = 1
        whole_relative_brightness = 2
        hdmi_input = 3
        colour_calibration = 5
        white_balance_position = 6
        blank_screen = 10
        black_border = 11
        hdmi_blank_screen = 12
        hdr_calibration = 13
        video_saturation = 14
        hdr_contrast = 17
        calibrate_white_balance = 18
        white_balance_calibrated = 19

    class WhiteBalancePositionLimit(IntEnum):
        minimum = 1
        maximum = 100
    def __init__(self, _io=None, _parent=None, _root=None):
        super(VideoSettings, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.header = self._io.read_bytes(1)
        if not self.header == b"\x33":
            raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, self._io, u"/seq/0")
        self.opcode = KaitaiStream.resolve_enum(VideoSettings.CommandOp, self._io.read_u1())
        _on = self.opcode
        if _on == VideoSettings.CommandOp.display_setting:
            pass
            self._raw_body = self._io.read_bytes(17)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = VideoSettings.DisplaySetting(_io__raw_body, self, self._root)
            self.body._read()
        elif _on == VideoSettings.CommandOp.relative_brightness:
            pass
            self._raw_body = self._io.read_bytes(17)
            _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
            self.body = VideoSettings.RelativeBrightness(_io__raw_body, self, self._root)
            self.body._read()
        else:
            pass
            self.body = self._io.read_bytes(17)
        self.checksum = self._io.read_u1()
        self._dirty = False


    def _fetch_instances(self):
        pass
        _on = self.opcode
        if _on == VideoSettings.CommandOp.display_setting:
            pass
            self.body._fetch_instances()
        elif _on == VideoSettings.CommandOp.relative_brightness:
            pass
            self.body._fetch_instances()
        else:
            pass


    def _write__seq(self, io=None):
        super(VideoSettings, self)._write__seq(io)
        self._io.write_bytes(self.header)
        self._io.write_u1(int(self.opcode))
        _on = self.opcode
        if _on == VideoSettings.CommandOp.display_setting:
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
        elif _on == VideoSettings.CommandOp.relative_brightness:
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
        self._io.write_u1(self.checksum)


    def _check(self):
        if len(self.header) != 1:
            raise kaitaistruct.ConsistencyError(u"header", 1, len(self.header))
        if not self.header == b"\x33":
            raise kaitaistruct.ValidationNotEqualError(b"\x33", self.header, None, u"/seq/0")
        _on = self.opcode
        if _on == VideoSettings.CommandOp.display_setting:
            pass
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
        elif _on == VideoSettings.CommandOp.relative_brightness:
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

    class BlackBorder(ReadWriteKaitaiStruct):
        """Whether picture borders are ignored. The reply's preceding length byte is not used to locate this value; an invalid boolean cannot confirm a setting.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.BlackBorder, self).__init__(_io)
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
            super(VideoSettings.BlackBorder, self)._write__seq(io)
            self._io.write_u1(self.is_on)


        def _check(self):
            if not self.is_on <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_on, None, u"/types/black_border/seq/0")
            self._dirty = False


    class BlankScreen(ReadWriteKaitaiStruct):
        """Whether a blank screen turns the strip off, how blank is detected, and each detection's delay."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.BlankScreen, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.is_on = self._io.read_u1()
            if not self.is_on <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_on, self._io, u"/types/blank_screen/seq/0")
            self.detection = KaitaiStream.resolve_enum(VideoSettings.BlankScreenDetection, self._io.read_u1())
            self.low_brightness_seconds = self._io.read_u2le()
            self.same_tone_seconds = self._io.read_u2le()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(VideoSettings.BlankScreen, self)._write__seq(io)
            self._io.write_u1(self.is_on)
            self._io.write_u1(int(self.detection))
            self._io.write_u2le(self.low_brightness_seconds)
            self._io.write_u2le(self.same_tone_seconds)


        def _check(self):
            if not self.is_on <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.is_on, None, u"/types/blank_screen/seq/0")
            self._dirty = False


    class DisplaySetting(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.DisplaySetting, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(VideoSettings.DisplaySettingId, self._io.read_u1())
            self.len = self._io.read_u1()
            _on = self.setting
            if _on == VideoSettings.DisplaySettingId.black_border:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = VideoSettings.BlackBorder(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == VideoSettings.DisplaySettingId.blank_screen:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = VideoSettings.BlankScreen(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == VideoSettings.DisplaySettingId.white_balance:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = VideoSettings.WhiteBalance(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == VideoSettings.DisplaySettingId.white_balance_position:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = VideoSettings.WhiteBalancePosition(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                self._raw_payload = self._io.read_bytes(self.len)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = VideoSettings.WholeRelativeBrightness(_io__raw_payload, self, self._root)
                self.payload._read()
            else:
                pass
                self.payload = self._io.read_bytes(self.len)
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.setting
            if _on == VideoSettings.DisplaySettingId.black_border:
                pass
                self.payload._fetch_instances()
            elif _on == VideoSettings.DisplaySettingId.blank_screen:
                pass
                self.payload._fetch_instances()
            elif _on == VideoSettings.DisplaySettingId.white_balance:
                pass
                self.payload._fetch_instances()
            elif _on == VideoSettings.DisplaySettingId.white_balance_position:
                pass
                self.payload._fetch_instances()
            elif _on == VideoSettings.DisplaySettingId.whole_relative_brightness:
                pass
                self.payload._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(VideoSettings.DisplaySetting, self)._write__seq(io)
            self._io.write_u1(int(self.setting))
            self._io.write_u1(self.len)
            _on = self.setting
            if _on == VideoSettings.DisplaySettingId.black_border:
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
            elif _on == VideoSettings.DisplaySettingId.blank_screen:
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
            elif _on == VideoSettings.DisplaySettingId.white_balance:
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
            elif _on == VideoSettings.DisplaySettingId.white_balance_position:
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
            elif _on == VideoSettings.DisplaySettingId.whole_relative_brightness:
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
            _on = self.setting
            if _on == VideoSettings.DisplaySettingId.black_border:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == VideoSettings.DisplaySettingId.blank_screen:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == VideoSettings.DisplaySettingId.white_balance:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == VideoSettings.DisplaySettingId.white_balance_position:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == VideoSettings.DisplaySettingId.whole_relative_brightness:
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
        """Reads one display setting."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.DisplaySettingQuery, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.setting = KaitaiStream.resolve_enum(VideoSettings.DisplaySettingId, self._io.read_u1())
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
            super(VideoSettings.DisplaySettingQuery, self)._write__seq(io)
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
                    raise kaitaistruct.ValidationNotEqualError(0, self.zeros[i], None, u"/types/display_setting_query/seq/1")

            self._dirty = False


    class RelativeBrightness(ReadWriteKaitaiStruct):
        """Brightness of each screen edge, as a percentage of the strip's."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.RelativeBrightness, self).__init__(_io)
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
            super(VideoSettings.RelativeBrightness, self)._write__seq(io)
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
            super(VideoSettings.RelativeBrightnessQuery, self).__init__(_io)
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
            super(VideoSettings.RelativeBrightnessQuery, self)._write__seq(io)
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


    class WhiteBalance(ReadWriteKaitaiStruct):
        """A position on the lamp's white-balance scale, sent as its red and blue gains. Not manual (0) leaves the gains to the lamp.
        """
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.WhiteBalance, self).__init__(_io)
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
            super(VideoSettings.WhiteBalance, self)._write__seq(io)
            self._io.write_u1(self.manual)
            self._io.write_u1(self.red)
            self._io.write_u1(self.blue)


        def _check(self):
            if not self.manual <= 1:
                raise kaitaistruct.ValidationGreaterThanError(1, self.manual, None, u"/types/white_balance/seq/0")
            self._dirty = False


    class WhiteBalancePosition(ReadWriteKaitaiStruct):
        """A directly reported position, independent of manual red and blue gains."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.WhiteBalancePosition, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.position = self._io.read_u1()
            if not self.position >= int(VideoSettings.WhiteBalancePositionLimit.minimum):
                raise kaitaistruct.ValidationLessThanError(int(VideoSettings.WhiteBalancePositionLimit.minimum), self.position, self._io, u"/types/white_balance_position/seq/0")
            if not self.position <= int(VideoSettings.WhiteBalancePositionLimit.maximum):
                raise kaitaistruct.ValidationGreaterThanError(int(VideoSettings.WhiteBalancePositionLimit.maximum), self.position, self._io, u"/types/white_balance_position/seq/0")
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(VideoSettings.WhiteBalancePosition, self)._write__seq(io)
            self._io.write_u1(self.position)


        def _check(self):
            if not self.position >= int(VideoSettings.WhiteBalancePositionLimit.minimum):
                raise kaitaistruct.ValidationLessThanError(int(VideoSettings.WhiteBalancePositionLimit.minimum), self.position, None, u"/types/white_balance_position/seq/0")
            if not self.position <= int(VideoSettings.WhiteBalancePositionLimit.maximum):
                raise kaitaistruct.ValidationGreaterThanError(int(VideoSettings.WhiteBalancePositionLimit.maximum), self.position, None, u"/types/white_balance_position/seq/0")
            self._dirty = False


    class WholeRelativeBrightness(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(VideoSettings.WholeRelativeBrightness, self).__init__(_io)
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
            super(VideoSettings.WholeRelativeBrightness, self)._write__seq(io)
            self._io.write_u1(self.level)


        def _check(self):
            if not self.level >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.level, None, u"/types/whole_relative_brightness/seq/0")
            if not self.level <= 100:
                raise kaitaistruct.ValidationGreaterThanError(100, self.level, None, u"/types/whole_relative_brightness/seq/0")
            self._dirty = False




VideoSettings.header = b'3'
VideoSettings.RelativeBrightness.selector = b'\x01'
VideoSettings.RelativeBrightnessQuery.selector = b'\x01'
