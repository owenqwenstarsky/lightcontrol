# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import ReadWriteKaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Encryption(ReadWriteKaitaiStruct):
    """Characteristic 2b12 marker and versioned session encryption envelopes.
    """

    class EncryptionVersion(IntEnum):
        plaintext = 0
        v1 = 1
        v2 = 2

    class MarkerFormat(IntEnum):
        version_only = 1
        with_protocol_id = 2

    class V1HandshakeStep(IntEnum):
        session_key = 1
        confirm = 2

    class V2HandshakeKind(IntEnum):
        response = 0
        request = 1
    def __init__(self, _io=None, _parent=None, _root=None):
        super(Encryption, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        pass
        self._dirty = False


    def _fetch_instances(self):
        pass


    def _write__seq(self, io=None):
        super(Encryption, self)._write__seq(io)


    def _check(self):
        self._dirty = False

    class Marker(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.Marker, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.format = KaitaiStream.resolve_enum(Encryption.MarkerFormat, self._io.read_u1())
            _on = self.format
            if _on == Encryption.MarkerFormat.version_only:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = Encryption.MarkerFormat1(_io__raw_body, self, self._root)
                self.body._read()
            elif _on == Encryption.MarkerFormat.with_protocol_id:
                pass
                self._raw_body = self._io.read_bytes_full()
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = Encryption.MarkerFormat2(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.format
            if _on == Encryption.MarkerFormat.version_only:
                pass
                self.body._fetch_instances()
            elif _on == Encryption.MarkerFormat.with_protocol_id:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(Encryption.Marker, self)._write__seq(io)
            self._io.write_u1(int(self.format))
            _on = self.format
            if _on == Encryption.MarkerFormat.version_only:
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
            elif _on == Encryption.MarkerFormat.with_protocol_id:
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
            _on = self.format
            if _on == Encryption.MarkerFormat.version_only:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            elif _on == Encryption.MarkerFormat.with_protocol_id:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
            self._dirty = False


    class MarkerFormat1(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.MarkerFormat1, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.version = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.MarkerFormat1, self)._write__seq(io)
            self._io.write_u1(self.version)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class MarkerFormat2(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.MarkerFormat2, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.version = self._io.read_u1()
            self.fast_connect = self._io.read_u1()
            self.protocol_type = self._io.read_u2be()
            self.protocol_code = self._io.read_u1()
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.MarkerFormat2, self)._write__seq(io)
            self._io.write_u1(self.version)
            self._io.write_u1(self.fast_connect)
            self._io.write_u2be(self.protocol_type)
            self._io.write_u1(self.protocol_code)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            self._dirty = False


    class V1Reply(ReadWriteKaitaiStruct):
        """A handshake reply after the communication key decrypts it."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V1Reply, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.magic = self._io.read_u1()
            if not self.magic == self._root.v1_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v1_handshake_magic, self.magic, self._io, u"/types/v1_reply/seq/0")
            self.step = KaitaiStream.resolve_enum(Encryption.V1HandshakeStep, self._io.read_u1())
            _on = self.step
            if _on == Encryption.V1HandshakeStep.session_key:
                pass
                self._raw_body = self._io.read_bytes(self._root.v1_random_size)
                _io__raw_body = KaitaiStream(BytesIO(self._raw_body))
                self.body = Encryption.V1SessionKey(_io__raw_body, self, self._root)
                self.body._read()
            else:
                pass
                self.body = self._io.read_bytes(self._root.v1_random_size)
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass
            _on = self.step
            if _on == Encryption.V1HandshakeStep.session_key:
                pass
                self.body._fetch_instances()
            else:
                pass


        def _write__seq(self, io=None):
            super(Encryption.V1Reply, self)._write__seq(io)
            self._io.write_u1(self.magic)
            self._io.write_u1(int(self.step))
            _on = self.step
            if _on == Encryption.V1HandshakeStep.session_key:
                pass
                _io__raw_body = KaitaiStream(BytesIO(bytearray(self._root.v1_random_size)))
                self._io.add_child_stream(_io__raw_body)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self._root.v1_random_size))
                def handler(parent, _io__raw_body=_io__raw_body):
                    self._raw_body = _io__raw_body.to_byte_array()
                    if len(self._raw_body) != self._root.v1_random_size:
                        raise kaitaistruct.ConsistencyError(u"raw(body)", self._root.v1_random_size, len(self._raw_body))
                    parent.write_bytes(self._raw_body)
                _io__raw_body.write_back_handler = KaitaiStream.WriteBackHandler(_pos2, handler)
                self.body._write__seq(_io__raw_body)
            else:
                pass
                self._io.write_bytes(self.body)
            self._io.write_u1(self.checksum)


        def _check(self):
            if not self.magic == self._root.v1_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v1_handshake_magic, self.magic, None, u"/types/v1_reply/seq/0")
            _on = self.step
            if _on == Encryption.V1HandshakeStep.session_key:
                pass
                if self.body._root != self._root:
                    raise kaitaistruct.ConsistencyError(u"body", self._root, self.body._root)
                if self.body._parent != self:
                    raise kaitaistruct.ConsistencyError(u"body", self, self.body._parent)
            else:
                pass
                if len(self.body) != self._root.v1_random_size:
                    raise kaitaistruct.ConsistencyError(u"body", self._root.v1_random_size, len(self.body))
            self._dirty = False


    class V1Request(ReadWriteKaitaiStruct):
        """A handshake request before the communication key encrypts it."""
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V1Request, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.magic = self._io.read_u1()
            if not self.magic == self._root.v1_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v1_handshake_magic, self.magic, self._io, u"/types/v1_request/seq/0")
            self.step = KaitaiStream.resolve_enum(Encryption.V1HandshakeStep, self._io.read_u1())
            self.random = self._io.read_bytes(self._root.v1_random_size)
            self.checksum = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.V1Request, self)._write__seq(io)
            self._io.write_u1(self.magic)
            self._io.write_u1(int(self.step))
            self._io.write_bytes(self.random)
            self._io.write_u1(self.checksum)


        def _check(self):
            if not self.magic == self._root.v1_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v1_handshake_magic, self.magic, None, u"/types/v1_request/seq/0")
            if len(self.random) != self._root.v1_random_size:
                raise kaitaistruct.ConsistencyError(u"random", self._root.v1_random_size, len(self.random))
            self._dirty = False


    class V1SessionKey(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V1SessionKey, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.key = self._io.read_bytes(self._root.v1_key_size)
            self.unknown_padding = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.V1SessionKey, self)._write__seq(io)
            self._io.write_bytes(self.key)
            self._io.write_bytes(self.unknown_padding)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_padding", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.key) != self._root.v1_key_size:
                raise kaitaistruct.ConsistencyError(u"key", self._root.v1_key_size, len(self.key))
            self._dirty = False


    class V2Counter(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2Counter, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.value = self._io.read_u4be()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.V2Counter, self)._write__seq(io)
            self._io.write_u4be(self.value)


        def _check(self):
            self._dirty = False


    class V2Frame(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2Frame, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.counter = Encryption.V2Counter(self._io, self, self._root)
            self.counter._read()
            self.sealed = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.counter._fetch_instances()


        def _write__seq(self, io=None):
            super(Encryption.V2Frame, self)._write__seq(io)
            self.counter._write__seq(self._io)
            self._io.write_bytes(self.sealed)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"sealed", 0, self._io.size() - self._io.pos())


        def _check(self):
            if self.counter._root != self._root:
                raise kaitaistruct.ConsistencyError(u"counter", self._root, self.counter._root)
            if self.counter._parent != self:
                raise kaitaistruct.ConsistencyError(u"counter", self, self.counter._parent)
            self._dirty = False


    class V2HandshakePrefix(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2HandshakePrefix, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.magic = self._io.read_bytes(2)
            if not self.magic == self._root.v2_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_handshake_magic, self.magic, self._io, u"/types/v2_handshake_prefix/seq/0")
            self.unknown_tail = self._io.read_bytes_full()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.V2HandshakePrefix, self)._write__seq(io)
            self._io.write_bytes(self.magic)
            self._io.write_bytes(self.unknown_tail)
            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(u"unknown_tail", 0, self._io.size() - self._io.pos())


        def _check(self):
            if len(self.magic) != 2:
                raise kaitaistruct.ConsistencyError(u"magic", 2, len(self.magic))
            if not self.magic == self._root.v2_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_handshake_magic, self.magic, None, u"/types/v2_handshake_prefix/seq/0")
            self._dirty = False


    class V2Identity(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2Identity, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.iv_key = self._io.read_bytes(self._root.v2_iv_key_size)
            self.sku = self._io.read_bytes(self._root.v2_sku_size)
            self.mac_wire_order = self._io.read_bytes(self._root.v2_mac_size)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.V2Identity, self)._write__seq(io)
            self._io.write_bytes(self.iv_key)
            self._io.write_bytes(self.sku)
            self._io.write_bytes(self.mac_wire_order)


        def _check(self):
            if len(self.iv_key) != self._root.v2_iv_key_size:
                raise kaitaistruct.ConsistencyError(u"iv_key", self._root.v2_iv_key_size, len(self.iv_key))
            if len(self.sku) != self._root.v2_sku_size:
                raise kaitaistruct.ConsistencyError(u"sku", self._root.v2_sku_size, len(self.sku))
            if len(self.mac_wire_order) != self._root.v2_mac_size:
                raise kaitaistruct.ConsistencyError(u"mac_wire_order", self._root.v2_mac_size, len(self.mac_wire_order))
            self._dirty = False


    class V2Request(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2Request, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = Encryption.V2RequestHeader(self._io, self, self._root)
            self.header._read()
            self.sealed = self._io.read_bytes(self._root.v2_iv_key_size + self.header.tag_length)
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()


        def _write__seq(self, io=None):
            super(Encryption.V2Request, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_bytes(self.sealed)


        def _check(self):
            if self.header._root != self._root:
                raise kaitaistruct.ConsistencyError(u"header", self._root, self.header._root)
            if self.header._parent != self:
                raise kaitaistruct.ConsistencyError(u"header", self, self.header._parent)
            if len(self.sealed) != self._root.v2_iv_key_size + self.header.tag_length:
                raise kaitaistruct.ConsistencyError(u"sealed", self._root.v2_iv_key_size + self.header.tag_length, len(self.sealed))
            self._dirty = False


    class V2RequestHeader(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2RequestHeader, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.magic = self._io.read_bytes(2)
            if not self.magic == self._root.v2_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_handshake_magic, self.magic, self._io, u"/types/v2_request_header/seq/0")
            self.kind = KaitaiStream.resolve_enum(Encryption.V2HandshakeKind, self._io.read_u1())
            if not self.kind == Encryption.V2HandshakeKind.request:
                raise kaitaistruct.ValidationNotEqualError(Encryption.V2HandshakeKind.request, self.kind, self._io, u"/types/v2_request_header/seq/1")
            self.nonce = self._io.read_bytes(self._root.v2_nonce_size)
            self.tag_length = self._io.read_u1()
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.V2RequestHeader, self)._write__seq(io)
            self._io.write_bytes(self.magic)
            self._io.write_u1(int(self.kind))
            self._io.write_bytes(self.nonce)
            self._io.write_u1(self.tag_length)


        def _check(self):
            if len(self.magic) != 2:
                raise kaitaistruct.ConsistencyError(u"magic", 2, len(self.magic))
            if not self.magic == self._root.v2_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_handshake_magic, self.magic, None, u"/types/v2_request_header/seq/0")
            if not self.kind == Encryption.V2HandshakeKind.request:
                raise kaitaistruct.ValidationNotEqualError(Encryption.V2HandshakeKind.request, self.kind, None, u"/types/v2_request_header/seq/1")
            if len(self.nonce) != self._root.v2_nonce_size:
                raise kaitaistruct.ConsistencyError(u"nonce", self._root.v2_nonce_size, len(self.nonce))
            self._dirty = False


    class V2Response(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2Response, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.header = Encryption.V2ResponseHeader(self._io, self, self._root)
            self.header._read()
            self.sealed = self._io.read_bytes(((self._root.v2_iv_key_size + self._root.v2_sku_size) + self._root.v2_mac_size) + self._root.v2_tag_size)
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.header._fetch_instances()


        def _write__seq(self, io=None):
            super(Encryption.V2Response, self)._write__seq(io)
            self.header._write__seq(self._io)
            self._io.write_bytes(self.sealed)


        def _check(self):
            if self.header._root != self._root:
                raise kaitaistruct.ConsistencyError(u"header", self._root, self.header._root)
            if self.header._parent != self:
                raise kaitaistruct.ConsistencyError(u"header", self, self.header._parent)
            if len(self.sealed) != ((self._root.v2_iv_key_size + self._root.v2_sku_size) + self._root.v2_mac_size) + self._root.v2_tag_size:
                raise kaitaistruct.ConsistencyError(u"sealed", ((self._root.v2_iv_key_size + self._root.v2_sku_size) + self._root.v2_mac_size) + self._root.v2_tag_size, len(self.sealed))
            self._dirty = False


    class V2ResponseHeader(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2ResponseHeader, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.magic = self._io.read_bytes(2)
            if not self.magic == self._root.v2_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_handshake_magic, self.magic, self._io, u"/types/v2_response_header/seq/0")
            self.kind = KaitaiStream.resolve_enum(Encryption.V2HandshakeKind, self._io.read_u1())
            if not self.kind == Encryption.V2HandshakeKind.response:
                raise kaitaistruct.ValidationNotEqualError(Encryption.V2HandshakeKind.response, self.kind, self._io, u"/types/v2_response_header/seq/1")
            self.nonce = self._io.read_bytes(self._root.v2_nonce_size)
            self._dirty = False


        def _fetch_instances(self):
            pass


        def _write__seq(self, io=None):
            super(Encryption.V2ResponseHeader, self)._write__seq(io)
            self._io.write_bytes(self.magic)
            self._io.write_u1(int(self.kind))
            self._io.write_bytes(self.nonce)


        def _check(self):
            if len(self.magic) != 2:
                raise kaitaistruct.ConsistencyError(u"magic", 2, len(self.magic))
            if not self.magic == self._root.v2_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_handshake_magic, self.magic, None, u"/types/v2_response_header/seq/0")
            if not self.kind == Encryption.V2HandshakeKind.response:
                raise kaitaistruct.ValidationNotEqualError(Encryption.V2HandshakeKind.response, self.kind, None, u"/types/v2_response_header/seq/1")
            if len(self.nonce) != self._root.v2_nonce_size:
                raise kaitaistruct.ConsistencyError(u"nonce", self._root.v2_nonce_size, len(self.nonce))
            self._dirty = False


    class V2SplitDataHeader(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Encryption.V2SplitDataHeader, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.magic = self._io.read_bytes(2)
            if not self.magic == self._root.v2_split_data_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_split_data_magic, self.magic, self._io, u"/types/v2_split_data_header/seq/0")
            self.count = self._io.read_u1()
            if not self.count == 2:
                raise kaitaistruct.ValidationNotEqualError(2, self.count, self._io, u"/types/v2_split_data_header/seq/1")
            self.counter = Encryption.V2Counter(self._io, self, self._root)
            self.counter._read()
            self._dirty = False


        def _fetch_instances(self):
            pass
            self.counter._fetch_instances()


        def _write__seq(self, io=None):
            super(Encryption.V2SplitDataHeader, self)._write__seq(io)
            self._io.write_bytes(self.magic)
            self._io.write_u1(self.count)
            self.counter._write__seq(self._io)


        def _check(self):
            if len(self.magic) != 2:
                raise kaitaistruct.ConsistencyError(u"magic", 2, len(self.magic))
            if not self.magic == self._root.v2_split_data_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_split_data_magic, self.magic, None, u"/types/v2_split_data_header/seq/0")
            if not self.count == 2:
                raise kaitaistruct.ValidationNotEqualError(2, self.count, None, u"/types/v2_split_data_header/seq/1")
            if self.counter._root != self._root:
                raise kaitaistruct.ConsistencyError(u"counter", self._root, self.counter._root)
            if self.counter._parent != self:
                raise kaitaistruct.ConsistencyError(u"counter", self, self.counter._parent)
            self._dirty = False


    class V2SplitHandshakeHeader(ReadWriteKaitaiStruct):
        def __init__(self, expected_kind, _io=None, _parent=None, _root=None):
            super(Encryption.V2SplitHandshakeHeader, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.expected_kind = expected_kind

        def _read(self):
            self.magic = self._io.read_bytes(2)
            if not self.magic == self._root.v2_split_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_split_handshake_magic, self.magic, self._io, u"/types/v2_split_handshake_header/seq/0")
            self.kind = self._io.read_u1()
            if not self.kind == self.expected_kind:
                raise kaitaistruct.ValidationNotEqualError(self.expected_kind, self.kind, self._io, u"/types/v2_split_handshake_header/seq/1")
            self.count = self._io.read_u1()
            if not self.count == (2 if self.expected_kind == 1 else 3):
                raise kaitaistruct.ValidationNotEqualError((2 if self.expected_kind == 1 else 3), self.count, self._io, u"/types/v2_split_handshake_header/seq/2")
            self.nonce = self._io.read_bytes(self._root.v2_nonce_size)
            if self.expected_kind == 1:
                pass
                self.tag_length = self._io.read_u1()
                if not self.tag_length == self._root.v2_split_tag_size:
                    raise kaitaistruct.ValidationNotEqualError(self._root.v2_split_tag_size, self.tag_length, self._io, u"/types/v2_split_handshake_header/seq/4")

            self._dirty = False


        def _fetch_instances(self):
            pass
            if self.expected_kind == 1:
                pass



        def _write__seq(self, io=None):
            super(Encryption.V2SplitHandshakeHeader, self)._write__seq(io)
            self._io.write_bytes(self.magic)
            self._io.write_u1(self.kind)
            self._io.write_u1(self.count)
            self._io.write_bytes(self.nonce)
            if self.expected_kind == 1:
                pass
                self._io.write_u1(self.tag_length)



        def _check(self):
            if len(self.magic) != 2:
                raise kaitaistruct.ConsistencyError(u"magic", 2, len(self.magic))
            if not self.magic == self._root.v2_split_handshake_magic:
                raise kaitaistruct.ValidationNotEqualError(self._root.v2_split_handshake_magic, self.magic, None, u"/types/v2_split_handshake_header/seq/0")
            if not self.kind == self.expected_kind:
                raise kaitaistruct.ValidationNotEqualError(self.expected_kind, self.kind, None, u"/types/v2_split_handshake_header/seq/1")
            if not self.count == (2 if self.expected_kind == 1 else 3):
                raise kaitaistruct.ValidationNotEqualError((2 if self.expected_kind == 1 else 3), self.count, None, u"/types/v2_split_handshake_header/seq/2")
            if len(self.nonce) != self._root.v2_nonce_size:
                raise kaitaistruct.ConsistencyError(u"nonce", self._root.v2_nonce_size, len(self.nonce))
            if self.expected_kind == 1:
                pass
                if not self.tag_length == self._root.v2_split_tag_size:
                    raise kaitaistruct.ValidationNotEqualError(self._root.v2_split_tag_size, self.tag_length, None, u"/types/v2_split_handshake_header/seq/4")

            self._dirty = False


    @property
    def v1_handshake_magic(self):
        if hasattr(self, '_m_v1_handshake_magic'):
            return self._m_v1_handshake_magic

        self._m_v1_handshake_magic = 231
        return getattr(self, '_m_v1_handshake_magic', None)

    def _invalidate_v1_handshake_magic(self):
        del self._m_v1_handshake_magic
    @property
    def v1_key_size(self):
        if hasattr(self, '_m_v1_key_size'):
            return self._m_v1_key_size

        self._m_v1_key_size = 16
        return getattr(self, '_m_v1_key_size', None)

    def _invalidate_v1_key_size(self):
        del self._m_v1_key_size
    @property
    def v1_random_size(self):
        if hasattr(self, '_m_v1_random_size'):
            return self._m_v1_random_size

        self._m_v1_random_size = 17
        return getattr(self, '_m_v1_random_size', None)

    def _invalidate_v1_random_size(self):
        del self._m_v1_random_size
    @property
    def v2_counter_size(self):
        if hasattr(self, '_m_v2_counter_size'):
            return self._m_v2_counter_size

        self._m_v2_counter_size = 4
        return getattr(self, '_m_v2_counter_size', None)

    def _invalidate_v2_counter_size(self):
        del self._m_v2_counter_size
    @property
    def v2_handshake_magic(self):
        if hasattr(self, '_m_v2_handshake_magic'):
            return self._m_v2_handshake_magic

        self._m_v2_handshake_magic = b"\xE7\x11"
        return getattr(self, '_m_v2_handshake_magic', None)

    def _invalidate_v2_handshake_magic(self):
        del self._m_v2_handshake_magic
    @property
    def v2_iv_key_size(self):
        if hasattr(self, '_m_v2_iv_key_size'):
            return self._m_v2_iv_key_size

        self._m_v2_iv_key_size = 8
        return getattr(self, '_m_v2_iv_key_size', None)

    def _invalidate_v2_iv_key_size(self):
        del self._m_v2_iv_key_size
    @property
    def v2_mac_size(self):
        if hasattr(self, '_m_v2_mac_size'):
            return self._m_v2_mac_size

        self._m_v2_mac_size = 6
        return getattr(self, '_m_v2_mac_size', None)

    def _invalidate_v2_mac_size(self):
        del self._m_v2_mac_size
    @property
    def v2_nonce_size(self):
        if hasattr(self, '_m_v2_nonce_size'):
            return self._m_v2_nonce_size

        self._m_v2_nonce_size = 12
        return getattr(self, '_m_v2_nonce_size', None)

    def _invalidate_v2_nonce_size(self):
        del self._m_v2_nonce_size
    @property
    def v2_sku_size(self):
        if hasattr(self, '_m_v2_sku_size'):
            return self._m_v2_sku_size

        self._m_v2_sku_size = 5
        return getattr(self, '_m_v2_sku_size', None)

    def _invalidate_v2_sku_size(self):
        del self._m_v2_sku_size
    @property
    def v2_split_chunk_size(self):
        if hasattr(self, '_m_v2_split_chunk_size'):
            return self._m_v2_split_chunk_size

        self._m_v2_split_chunk_size = 20
        return getattr(self, '_m_v2_split_chunk_size', None)

    def _invalidate_v2_split_chunk_size(self):
        del self._m_v2_split_chunk_size
    @property
    def v2_split_data_magic(self):
        if hasattr(self, '_m_v2_split_data_magic'):
            return self._m_v2_split_data_magic

        self._m_v2_split_data_magic = b"\xE7\x1A"
        return getattr(self, '_m_v2_split_data_magic', None)

    def _invalidate_v2_split_data_magic(self):
        del self._m_v2_split_data_magic
    @property
    def v2_split_final(self):
        if hasattr(self, '_m_v2_split_final'):
            return self._m_v2_split_final

        self._m_v2_split_final = 255
        return getattr(self, '_m_v2_split_final', None)

    def _invalidate_v2_split_final(self):
        del self._m_v2_split_final
    @property
    def v2_split_handshake_magic(self):
        if hasattr(self, '_m_v2_split_handshake_magic'):
            return self._m_v2_split_handshake_magic

        self._m_v2_split_handshake_magic = b"\xE7\x19"
        return getattr(self, '_m_v2_split_handshake_magic', None)

    def _invalidate_v2_split_handshake_magic(self):
        del self._m_v2_split_handshake_magic
    @property
    def v2_split_tag_size(self):
        if hasattr(self, '_m_v2_split_tag_size'):
            return self._m_v2_split_tag_size

        self._m_v2_split_tag_size = 12
        return getattr(self, '_m_v2_split_tag_size', None)

    def _invalidate_v2_split_tag_size(self):
        del self._m_v2_split_tag_size
    @property
    def v2_tag_size(self):
        if hasattr(self, '_m_v2_tag_size'):
            return self._m_v2_tag_size

        self._m_v2_tag_size = 16
        return getattr(self, '_m_v2_tag_size', None)

    def _invalidate_v2_tag_size(self):
        del self._m_v2_tag_size

