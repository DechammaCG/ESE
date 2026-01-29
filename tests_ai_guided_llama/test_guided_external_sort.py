from src.external_sort import *
import pytest


def test_split_block():
    filename = "test.txt"
    with open(filename, "w") as file:
        for i in range(100):
            file.write(f"{i}\n")

    splitter = FileSplitter(filename)
    splitter.split(10)

    assert splitter.get_block_filenames() == ["block_0.dat", "block_1.dat"]


def test_merge_blocks():
    filenames = ["file1.txt", "file2.txt"]
    outfilename = "output.txt"
    buffer_size = 10

    splitter = FileSplitter("test.txt")
    splitter.split(10)

    merger = FileMerger(NWayMerge())
    merger.merge(splitter.get_block_filenames(), outfilename, buffer_size)


def test_sort_function():
    filename = "test.txt"
    with open(filename, "w") as file:
        for i in range(100):
            file.write(f"{i}\n")

    sorter = ExternalSort(10)
    sorter.sort(filename)

    assert os.stat(filename + ".out").st_size > 0


def test_get_number_blocks():
    filename = "test.txt"
    with open(filename, "w") as file:
        for i in range(100):
            file.write(f"{i}\n")

    sorter = ExternalSort(10)
    assert sorter.get_number_blocks(filename, 10) == 11


def test_parse_memory():
    assert parse_memory("100M") == 1073741824
    assert parse_memory("1024k") == 1048576