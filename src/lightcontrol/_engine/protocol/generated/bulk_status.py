# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class BulkStatus(ReadWriteKaitaiStruct):
    """One query for several observations, and the names its reply uses for them. Each lamp's schema owns the reply."""

    class DeviceInfoKind(IntEnum):
        ble = 16
        wifi = 17

    class Domain(IntEnum):
        power = 1
        brightness = 4
        colour_mode = 5
        device_info = 7
        sleep = 17
        wake = 18
        timers = 35
        source_mode = 44
        parts = 48
        indexed_parts = 54
        physical_ic_count = 64
        power_on_behaviour = 65
        source_parts = 66
        gradual = 163
        segments = 165

    class Mode(IntEnum):
        scene = 4
        diy = 10
        whole_static = 13
        rhythm_flag_music = 15
        music = 19
        big_endian_static = 20
        static = 21
        music_indicator = 22
    def __init__(self, _io=None, _parent=None, _root=None):
        super(BulkStatus, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(BulkStatus, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class Query(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(BulkStatus.Query, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = self._io.read_bytes(1)
            if not self.header == b"\xAC":
                raise kaitaistruct.ValidationNotEqualError(b"\xAC", self.header, self._io, u"/types/query/seq/0")
            self.body = BulkStatus.QueryBody(self._io, self, self._root)
            self.body._read()
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.body._fetch_instances()


        def _write__seq(self, io=None):
            super(BulkStatus.Query, self)._write__seq(io)
            self._io.write_bytes(self.header)
            self.body._write__seq(self._io)
            self._io.write_u1(self.checksum)


        def _check(self):
            if len(self.header) != 1:
                raise kaitaistruct.ConsistencyError(u"header", 1, len(self.header))
            if not self.header == b"\xAC":
                raise kaitaistruct.ValidationNotEqualError(b"\xAC", self.header, None, u"/types/query/seq/0")
            if self.body._root != self._root:
                raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
            if self.body._parent != self:
                raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            self._dirty = False


    class QueryBody(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(BulkStatus.QueryBody, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.command = self._io.read_bytes(1)
            if not self.command == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.command, self._io, u"/types/query_body/seq/0")
            self.num_domains = self._io.read_u1()
            if not self.num_domains <= self.capacity:
                raise kaitaistruct.ValidationGreaterThanError(self.capacity, self.num_domains, self._io, u"/types/query_body/seq/1")
            self.domains = []
            for i in range(self.num_domains):
                self.domains.append(KaitaiStream.resolve_enum(BulkStatus.Domain, self._io.read_u1()))
                if not isinstance(self.domains[i], BulkStatus.Domain):
                    raise kaitaistruct.ValidationNotInEnumError(self.domains[i], self._io, u"/types/query_body/seq/2")

            self.padding = self._io.read_bytes(self.capacity - self.num_domains)
            self._dirty = False


        def _fetch_instances(self):
            pass
            for i in range(len(self.domains)):
                pass



        def _write__seq(self, io=None):
            super(BulkStatus.QueryBody, self)._write__seq(io)
            self._io.write_bytes(self.command)
            self._io.write_u1(self.num_domains)
            for i in range(len(self.domains)):
                pass
                self._io.write_u1(int(self.domains[i]))

            self._io.write_bytes(self.padding)


        def _check(self):
            if len(self.command) != 1:
                raise kaitaistruct.ConsistencyError(u"command", 1, len(self.command))
            if not self.command == b"\x03":
                raise kaitaistruct.ValidationNotEqualError(b"\x03", self.command, None, u"/types/query_body/seq/0")
            if not self.num_domains <= self.capacity:
                raise kaitaistruct.ValidationGreaterThanError(self.capacity, self.num_domains, None, u"/types/query_body/seq/1")
            if len(self.domains) != self.num_domains:
                raise kaitaistruct.ConsistencyError(u"domains", self.num_domains, len(self.domains))
            for i in range(len(self.domains)):
                pass
                if not isinstance(self.domains[i], BulkStatus.Domain):
                    raise kaitaistruct.ValidationNotInEnumError(self.domains[i], None, u"/types/query_body/seq/2")

            if len(self.padding) != self.capacity - self.num_domains:
                raise kaitaistruct.ConsistencyError(u"padding", self.capacity - self.num_domains, len(self.padding))
            self._dirty = False

        @property
        def capacity(self):
            if hasattr(self, '_m_capacity'):
                return self._m_capacity

            self._m_capacity = 16
            return getattr(self, '_m_capacity', None)

        def _invalidate_capacity(self):
            del self._m_capacity



BulkStatus.Query.header = b'\xac'
BulkStatus.QueryBody.command = b'\x03'
