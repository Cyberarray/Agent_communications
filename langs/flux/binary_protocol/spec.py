"""
Zero-Copy Binary Wire Protocol (v0.1)
Header: [4 bytes magic][1 byte version][1 byte type][2 bytes payload_len]
"""
MAGIC = b'SWRM'
VERSION = 0x01
