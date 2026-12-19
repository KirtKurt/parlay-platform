"""BBS network error must not kill official scoring."""
import hashlib

from ks1.inventory import encode
from ks1.live_inputs import bbs_network_error, bbs_rate_limited, degraded_bbs_capture


def test_bbs_network_error_is_degradable():
    receipt = {"provider": "bbs", "status": "NETWORK_ERROR", "body_shape": None}
    assert bbs_network_error(receipt)
    assert not bbs_rate_limited(receipt)
    captured = degraded_bbs_capture(receipt)
    assert captured["payload"] == {"data": []}
    assert captured["receipt"]["degraded"] == "bbs_network_error"
    assert captured["receipt"]["sha256"] == hashlib.sha256(encode({"data": []})).hexdigest()
    assert captured["receipt"]["as_of"]


def test_bbs_429_still_degradable():
    receipt = {"provider": "bbs", "status": 429}
    assert bbs_rate_limited(receipt)
    captured = degraded_bbs_capture(receipt)
    assert captured["receipt"]["degraded"] == "bbs_rate_limited"
