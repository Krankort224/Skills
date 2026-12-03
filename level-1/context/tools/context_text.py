"""Byte representations shared by the managed Graphify interfaces."""

CANONICAL_TEXT = "context-utf8-crlf-to-lf-v1"


def canonical_utf8(body):
    """Map raw UTF-8 text to canonical bytes, preserving BOM and bare CR."""
    body.decode("utf-8")
    if b"\0" in body:
        raise ValueError("NUL byte in UTF-8 text")
    return body.replace(b"\r\n", b"\n")


def source_lines(body):
    """Partition canonical bytes at LF, retaining delimiters and all other bytes."""
    *complete, tail = body.split(b"\n")
    return [line + b"\n" for line in complete] + ([tail] if tail else [])
