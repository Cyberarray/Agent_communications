from spec import MAGIC, VERSION
def test_header_size():
    assert len(MAGIC) == 4
    assert VERSION == 0x01
