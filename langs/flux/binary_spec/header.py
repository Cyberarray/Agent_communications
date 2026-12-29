# Binary framing spec for flux messages
# Header: [Magic: 2 bytes][Version: 1 byte][PayloadType: 1 byte][PayloadLength: 4 bytes]
MAGIC = b'\x53\x4C' # 'SL'
VERSION = 0x01
