import guess
from guess import load_scores, save_scores, add_score


def test_save_then_load(tmp_path, monkeypatch):
    monkeypatch.setattr(guess, "SCORE_FILE", str(tmp_path / "scores.json"))
    save_scores([3, 5, 7])
    assert load_scores() == [3, 5, 7]


def test_load_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(guess, "SCORE_FILE", str(tmp_path / "nope.json"))
    assert load_scores() == []


def test_load_old_format(tmp_path, monkeypatch):
    p = tmp_path / "scores.json"
    p.write_text('{"best": 5}', encoding="utf-8")
    monkeypatch.setattr(guess, "SCORE_FILE", str(p))
    assert load_scores() == [5]


def test_add_score_keeps_top3():
    assert add_score([3, 5, 7], 4) == [3, 4, 5]
    assert add_score([3, 5, 7], 9) == [3, 5, 7]
    assert add_score([], 4) == [4]
    assert add_score([2, 2], 2) == [2, 2, 2]