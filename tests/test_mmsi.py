from mmsi_check.mmsi import check, compact


def test_kinds():
    assert check("232123456").ok and check("232123456").kind == "ship"
    assert check("232-123-456").compact == "232123456"
    assert compact("232 123 456") == "232123456"
    assert check("023212345").kind == "group" and check("023212345").ok
    assert check("003660001").kind == "coast" and check("003660001").mid == "366"
    assert check("111366001").kind == "sar-aircraft" and check("111366001").ok
    assert check("973660001").kind == "sar-ais" and check("973660001").ok
    assert check("983660001").kind == "associated"
    assert check("993660001").kind == "aton"
    assert check("836600001").kind == "handheld" and check("836600001").ok


def test_bad():
    assert check("").reason == "empty"
    assert check("23212345").reason == "bad-length"
    assert check("2321234567").reason == "bad-length"
    assert check("23212345A").reason == "bad-format"
    assert check("123456789").reason == "bad-format"  # does not match a documented pattern
    assert check("200123456").reason == "unknown-mid"  # 200 is not an allocated MID
    assert check("200123456").kind == "ship"
