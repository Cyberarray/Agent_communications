# Binary Header Spec (v0.1)
# [4 bytes: Magic] [2 bytes: Version] [2 bytes: MsgType] [4 bytes: PayloadLen]
MAGIC = b'FLUX'
HEADER_FORMAT = ">4sHHI"
HEADER_SIZE = 12
