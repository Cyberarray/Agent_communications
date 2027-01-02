from frame import frame_message, unframe_message

def test_framing():
    payload = b'hello world'
    framed = frame_message(0x03, payload)
    assert len(framed) == 8 + len(payload)
    m_type, m_payload = unframe_message(framed)
    assert m_type == 0x03
    assert m_payload == payload
    print("Framing test passed")

if __name__ == "__main__":
    test_framing()
