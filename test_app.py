from app import JobStore, match_score
def test_store():
    s=JobStore(); s.add({"company":"EY"}); assert s.all()[0]["company"]=="EY"
def test_score():
    assert match_score(["Python","MongoDB"],["Python","MongoDB","AI"])==67
