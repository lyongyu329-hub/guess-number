import guess
from guess import load_best, save_best


def test_save_then_load(tmp_path, monkeypatch):
    monkeypatch.setattr(guess, "SCORE_FILE", str(tmp_path / "scores.json"))
    save_best(3)
    assert load_best() == 3


def test_load_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(guess, "SCORE_FILE", str(tmp_path / "nope.json"))
    assert load_best() is None


def test_load_broken_file(tmp_path, monkeypatch):
    p = tmp_path / "scores.json"
    p.write_text("{坏掉的json", encoding="utf-8")
    monkeypatch.setattr(guess, "SCORE_FILE", str(p))
    assert load_best() is None