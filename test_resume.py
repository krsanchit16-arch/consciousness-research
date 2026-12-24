"""An interrupted round is carried on, not skipped. No agents or API calls: spending and spawning are faked."""
import fund
calls, money, saved = [], {"a": 1.0, "b": 1.0}, []
fund.spent = lambda n: money[n]
fund.save_state = lambda st: saved.append(st["round_open"])
fund.subprocess = type("S", (), {"run": staticmethod(lambda c, **k: calls.append((c[2], k["env"]["BUDGET_USD"]))), "DEVNULL": None})
roster = [{"name": "a"}, {"name": "b"}]
st = {"round": 5, "round_start": 1.0, "agents": {"a": {"budget": .5}, "b": {"budget": .5}}}
fund.start_round(st, roster)
assert st["round"] == 6 and st["round_start"] > 1 and calls == [("a", "0.50"), ("b", "0.50")] and saved[0]
t = st["round_start"]; calls.clear(); money.update(a=1.5, b=1.2)      # killed: a is done, b has 0.30 left
fund.start_round(st, roster)
assert st["round"] == 6 and st["round_start"] == t and calls == [("b", "0.30")]
st["round_open"] = False; calls.clear()                                 # scored: next round opens normally
fund.start_round(st, roster)
assert st["round"] == 7 and st["round_start"] > t and len(calls) == 2
print("resume: all checks passed")
