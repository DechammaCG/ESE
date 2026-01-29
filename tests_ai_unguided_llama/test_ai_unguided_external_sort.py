from src.external_sort import *

import pytest

@pytest.fixture
def test_file():
    with open('test.txt', 'w') as f:
        for i in range(10):
            f.write(f'{i}\n')

    return 'test.txt'

def test_init(test_file):
    splitter = FileSplitter(test_file)
    assert splitter.filename == test_file
    assert splitter.block_filenames == []

def test_write_block():
    splitter = FileSplitter('test.txt')
    splitter.write_block('hello world', 0)
    with open('block_0.dat', 'r') as f:
        assert f.read() == 'hello world'

def test_get_block_filenames():
    splitter = FileSplitter('test.txt')
    splitter.write_block('hello world', 0)
    splitter.write_block('goodbye world', 1)
    assert splitter.get_block_filenames() == ['block_0.dat', 'block_1.dat']

def test_split():
    splitter = FileSplitter('test.txt')
    splitter.split(10, key=lambda x: int(x))
    with open('block_0.dat', 'r') as f:
        lines = [line.strip() for line in f.readlines()]
        assert sorted(lines) == ['0\n', '1\n', '2\n', '3\n', '4\n', '5\n', '6\n', '7\n', '8\n', '9\n']

def test_cleanup():
    splitter = FileSplitter('test.txt')
    splitter.write_block('hello world', 0)
    splitter.cleanup()
    assert not os.path.exists('block_0.dat')

def test_unshift():
    files_array = FilesArray(['file1.txt', 'file2.txt'])
    files_array.unshift(0)
    assert files_array.buffers[0] is None

@pytest.fixture
def merge_strategy():
    return NWayMerge()

class TestFilesArray:
    def test_get_dict(self):
        files_array = FilesArray([['line1'], ['line2']])
        assert len(files_array.get_dict()) == 2

    def test_refresh(self, monkeypatch):
        files_array = FilesArray([['line1'], ['line2']])

        @monkeypatch.object(list, 'append')
        def mock_append(file_array):
            pass

        files_array.buffers[0] = None
        files_array.refresh()
        assert list(files_array.buffers.values()).count(None) == 1
        assert len(files_array.get_dict()) == 2

    def test_unshift(self):
        files_array = FilesArray([['line1'], ['line2']])
        value = files_array.unshift(0)
        assert value == 'line1'

def test_get_file_handles(merge_strategy, capsys):
    merge_strategy.select(['a', 'b'])

    file_merger = FileMerger(merge_strategy)
    file_merger.merge(['file1.txt', 'file2.txt'], 'output.txt', 10)

    captured = capsys.readouterr()
    assert 'line1\n' in captured.out
    assert 'line2\n' in captured.out

class TestFileMerger:
    def test_merge(self, merge_strategy):
        file_merger = FileMerger(merge_strategy)
        file_merger.merge(['file1.txt', 'file2.txt'], 'output.txt', 10)

@pytest.fixture
def external_sort(block_size=1024):
    return ExternalSort(block_size)

class TestExternalSort:
    def test_sort(self, test_file, external_sort):
        external_sort.sort(test_file)
        assert os.stat(test_file + '.out').st_size > 0

    def test_get_number_blocks(self, external_sort):
        external_sort.sort('test.txt')
        assert external_sort.get_number_blocks('test.txt', 1024) == 1