# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Framing(ReadWriteKaitaiStruct):

    class FinalIndex(IntEnum):
        byte_index = 255
        word_index = 65535

    class Prefix(IntEnum):
        command = 51
        early_upload = 161
        byte_index_upload = 163
        word_index_upload = 164
        query = 170
        bulk = 172
        report = 238
    def __init__(self, _io=None, _parent=None, _root=None):
        super(Framing, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(Framing, self)._write__seq(io)


    def _check(self):
        self._dirty = False


