# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from . import framing


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class EarlyUpload(ReadWriteKaitaiStruct):
    """An upload is a run of 20-byte A1 frames: A1, the command 02, a frame index,
    16 payload bytes and an XOR checksum. Frame 0 carries the number of data frames,
    data frames count up from 1, and frame 0xff ends the upload. Reassembled data
    frames hold the body, zero-padded to whole frames.
    """
    def __init__(self, _io=None, _parent=None, _root=None):
        super(EarlyUpload, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(EarlyUpload, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class End(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EarlyUpload.End, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/end/seq/0")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(EarlyUpload.End, self)._write__seq(io)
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
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/end/seq/0")

            self._dirty = False


    class FrameBody(ReadWriteKaitaiStruct):
        """One frame after its A1 byte, without the checksum."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EarlyUpload.FrameBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.command = self._io.read_bytes(1)
            if not self.command == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.command, self._io, u"/types/frame_body/seq/0")
            self.index = self._io.read_u1()
            _on = self.index
            if _on == int(framing.Framing.FinalIndex.byte_index):
                pass
                self._raw_payload = self._io.read_bytes(16)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = EarlyUpload.End(_io__raw_payload, self, self._root)
                self.payload._read()
            elif _on == 0:
                pass
                self._raw_payload = self._io.read_bytes(16)
                _io__raw_payload = KaitaiStream(BytesIO(self._raw_payload))
                self.payload = EarlyUpload.Start(_io__raw_payload, self, self._root)
                self.payload._read()
            else:
                pass
                self.payload = self._io.read_bytes(16)
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.index
            if _on == int(framing.Framing.FinalIndex.byte_index):
                pass
                self.payload._fetch_instances()
            elif _on == 0:
                pass
                self.payload._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(EarlyUpload.FrameBody, self)._write__seq(io)
            self._io.write_bytes(self.command)
            self._io.write_u1(self.index)
            _on = self.index
            if _on == int(framing.Framing.FinalIndex.byte_index):
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", 16, len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            elif _on == 0:
                pass
                _io__raw_payload = KaitaiStream(BytesIO(bytearray(16)))
                self._io.add_child_stream(_io__raw_payload)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (16))
                def handler(parent, _io__raw_payload=_io__raw_payload):
                    self._raw_payload = _io__raw_payload.to_byte_array()
                    if len(self._raw_payload) != 16:
                        raise kaitaistruct.ConsistencyError(u"raw(payload)", 16, len(self._raw_payload))
                    parent.write_bytes(self._raw_payload)
                _io__raw_payload.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.payload._write__seq(_io__raw_payload)
            else:
                pass
                self._io.write_bytes(self.payload)


        def _check(self):
            if len(self.command) != 1:
                raise kaitaistruct.ConsistencyError(u"command", 1, len(self.command))
            if not self.command == b"\x02":
                raise kaitaistruct.ValidationNotEqualError(b"\x02", self.command, None, u"/types/frame_body/seq/0")
            _on = self.index
            if _on == int(framing.Framing.FinalIndex.byte_index):
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            elif _on == 0:
                pass
                if self.payload._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"payload", self._root, self.payload._root)
                if self.payload._parent != self:
                    raise kaitaistruct.ConsistencyError(u"payload", self, self.payload._parent)
            else:
                pass
                if len(self.payload) != 16:
                    raise kaitaistruct.ConsistencyError(u"payload", 16, len(self.payload))
            self._dirty = False


    class Start(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(EarlyUpload.Start, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.data_frames = self._io.read_u1()
            if not self.data_frames >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.data_frames, self._io, u"/types/start/seq/0")
            self.padding = []
            i = 0
            while not self._io.is_eof():
                self.padding.append(self._io.read_u1())
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], self._io, u"/types/start/seq/1")
                i += 1

            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.padding)):
                pass



        def _write__seq(self, io=None):
            super(EarlyUpload.Start, self)._write__seq(io)
            self._io.write_u1(self.data_frames)
            for i in range(len(self.padding)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())
                self._io.write_u1(self.padding[i])

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if not self.data_frames >= 1:
                raise kaitaistruct.ValidationLessThanError(1, self.data_frames, None, u"/types/start/seq/0")
            for i in range(len(self.padding)):
                pass
                if not self.padding[i] == 0:
                    raise kaitaistruct.ValidationNotEqualError(0, self.padding[i], None, u"/types/start/seq/1")

            self._dirty = False




EarlyUpload.FrameBody.command = b'\x02'
