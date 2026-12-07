from __future__ import annotations

import hashlib
import importlib.abc
import importlib.util
import json
import sys
import zlib
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

_P1 = bytes.fromhex("f3ff37e5d3424b78bd8e6b8f87f84927")
_P2 = bytes.fromhex("dfcc2dd0f51eef51d3ccae2dfbedded6")
_INSTALLED = False


def _load_bundle() -> dict[str, dict]:
    data = (Path(__file__).resolve().parent / "runtime.dat").read_bytes()
    s0, nonce, body = data[:16], data[16:28], data[28:]
    digest = hashlib.sha256(s0 + b"::" + _P1 + b"::" + _P2).digest()
    raw = zlib.decompress(AESGCM(digest).decrypt(nonce, body, None))
    return json.loads(raw.decode("utf-8"))


class _RuntimeLoader(importlib.abc.Loader):
    def __init__(self, mod_name: str, entry: dict) -> None:
        self._mod_name = mod_name
        self._entry = entry

    def create_module(self, spec):
        return None

    def exec_module(self, module) -> None:
        if self._entry.get("pkg"):
            module.__path__ = []
        code = compile(self._entry["src"], f"<runtime:{self._mod_name}>", "exec")
        exec(code, module.__dict__)


class _RuntimeFinder(importlib.abc.MetaPathFinder):
    def __init__(self, bundle: dict[str, dict]) -> None:
        self._bundle = bundle

    def find_spec(self, fullname: str, path=None, target=None):
        entry = self._bundle.get(fullname)
        if entry is None:
            return None
        return importlib.util.spec_from_loader(
            fullname,
            _RuntimeLoader(fullname, entry),
            is_package=bool(entry.get("pkg")),
        )


def install_runtime() -> None:
    global _INSTALLED
    if _INSTALLED:
        return
    bundle = _load_bundle()
    sys.meta_path.insert(0, _RuntimeFinder(bundle))
    _INSTALLED = True


install_runtime()

from _app_main import build_application, main  # noqa: E402

__all__ = ["build_application", "main"]


if __name__ == "__main__":
    main()
