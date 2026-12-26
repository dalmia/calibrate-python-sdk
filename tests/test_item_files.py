import base64

import pytest

from calibrate.item_files import FILE_TYPES, item_file
from calibrate.types import ChatTurn


@pytest.mark.parametrize("name, mime", [("Rash.JPG", "image/jpeg"), ("clip.mov", "video/quicktime"), ("note.opus", "audio/ogg")])
def test_item_file_sends_the_file_as_a_data_address(tmp_path, name, mime):
    (tmp_path / name).write_bytes(b"\x00file")
    data = item_file(tmp_path / name)["data"]
    head, body = data.split(",")
    assert head == f"data:{mime};base64"
    assert base64.b64decode(body) == b"\x00file"


def test_item_file_goes_on_a_message(tmp_path):
    (tmp_path / "rash.png").write_bytes(b"x")
    turn = ChatTurn(role="user", content="", file=item_file(str(tmp_path / "rash.png")))
    assert turn.dict()["file"] == {"data": "data:image/png;base64,eA=="}


@pytest.mark.parametrize("name, body, words", [("notes.pdf", b"x", "must end in"), ("a.png", b"", "is empty")])
def test_item_file_refuses_what_the_api_would(tmp_path, name, body, words):
    (tmp_path / name).write_bytes(body)
    with pytest.raises(ValueError, match=words):
        item_file(tmp_path / name)


def test_item_file_refuses_a_large_file(tmp_path, monkeypatch):
    monkeypatch.setattr("calibrate.item_files.MAX_FILE_BYTES", 3)
    (tmp_path / "a.png").write_bytes(b"1234")
    with pytest.raises(ValueError, match="25 MB"):
        item_file(tmp_path / "a.png")


def test_every_file_type_is_one_the_api_takes():
    assert {m.split("/")[0] for m in FILE_TYPES.values()} == {"image", "video", "audio"}
