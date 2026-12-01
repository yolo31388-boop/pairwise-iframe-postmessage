import pytest
import web.iframemsg as mod

CASES = [
    ("ifm_handshake_ready", (1,)),
    ("ifm_origin_whitelist", (1,)),
    ("ifm_latest_wins", (1,)),
    ("ifm_height_report", (1,)),
    ("ifm_session_isolated", (1,)),
    ("ifm_route_notify", (1,)),
    ("load_iframemsg", (1,)),
    ("build_iframemsg", (1,)),
    ("render_iframemsg", (1,)),
    ("validate_iframemsg", (1,)),
    ("metrics_iframemsg", (1,)),
    ("audit_iframemsg", (1,)),
    ("fallback_iframemsg", (1,)),
    ("determinism_iframemsg", (1,)),
    ("replay_iframemsg", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
