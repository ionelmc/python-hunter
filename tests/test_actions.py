from hunter.actions import CodePrinter


def test_stream_path(tmp_path):
    path = str(tmp_path / 'trace.log')
    action = CodePrinter(stream=path)
    try:
        action.output('hello\n')
        with open(path) as fh:
            assert fh.read() == 'hello\n'
        # the same path must reuse the open file
        assert CodePrinter(stream=path).stream is action.stream
    finally:
        action._stream_cache.pop(path).close()
