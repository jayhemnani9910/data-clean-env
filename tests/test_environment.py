from examples.scripted_policy import PLANS
from models import DataCleanAction
from server.data_clean_environment import DataCleanEnvironment


def test_fix_types_ends_when_all_checks_pass() -> None:
    env = DataCleanEnvironment()
    obs = env.reset(task_name="fix_types")
    for action in PLANS["fix_types"]:
        assert not obs.done
        obs = env.step(DataCleanAction(**action))

    assert obs.issues_fixed == obs.total_issues == 9
    assert obs.score == 0.99
    assert obs.done
