import subprocess

import greet


def test_render_template(monkeypatch):
    calls = []

    def fake_run(command, **kwargs):
        calls.append((command, kwargs))
        return subprocess.CompletedProcess(command, 0, stdout="Hello, Ada!\n", stderr="")

    monkeypatch.setattr(subprocess, "run", fake_run)

    assert greet.render_template("Hello, $NAME!", "Ada") == "Hello, Ada!"
    command, kwargs = calls[0]
    assert command == 'echo "Hello, $NAME!"'
    assert kwargs["env"]["NAME"] == "Ada"
