# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class LampReports(ReadWriteKaitaiStruct):
    """Names for what a lamp sends unasked after a change. Each lamp's schema owns the messages."""

    class DetailKind(IntEnum):
        light_status = 1
        speaker_status = 2
        hdmi_input = 3
        white_balance_complete = 18

    class DreamviewKind(IntEnum):
        switch = 1

    class Report(IntEnum):
        brightness = 32
        physical_ic_count = 33
        installed_light_count = 34
        detail = 48
        members = 64
        dreamview = 96
    def __init__(self, _io=None, _parent=None, _root=None):
        super(LampReports, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(LampReports, self)._write__seq(io)


    def _check(self):
        self._dirty = False


