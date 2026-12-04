import pytest
import web.daterange as mod

CASES = [
    ("drg_order_constraint", (1,)),
    ("drg_same_day", (1,)),
    ("drg_panel_follow", (1,)),
    ("drg_quick_inclusive", (1,)),
    ("drg_direction_fix", (1,)),
    ("drg_submit_validate", (1,)),
    ("load_daterange", (1,)),
    ("build_daterange", (1,)),
    ("render_daterange", (1,)),
    ("validate_daterange", (1,)),
    ("metrics_daterange", (1,)),
    ("audit_daterange", (1,)),
    ("fallback_daterange", (1,)),
    ("determinism_daterange", (1,)),
    ("replay_daterange", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
