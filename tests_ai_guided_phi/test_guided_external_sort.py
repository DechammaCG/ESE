from src.external_sort import *

def test_FileSplitter_write_block():
    splitter = FileSplitter("testfile")
    lines = ["line1", "line2"]
    block_number = 0
    splitter.write_block(lines, block_number)
    
    assert os.path.exists(splitter.get_block_filenames()[0])
    with open(splitter.get_block_filenames()[0], "r") as f:
        content = f.read()
        lines, block_number2 = [content], 1
        
    assert splitter.write_block("line3", block_number) == ("line3\n", 2)
    
def test_FileSplitter_get_block_filenames():
    filename = "testfile"
    with open(filename, "w") as f: pass
    splitter = FileSplitter(filename)
    lines = ["line1"]
    block_number = 0
    
    assert splitter.write_block("".join(lines), block0) == ("line1\n", 0)
    filenames = [os.path.basename(f).format(i) for i in range(3)]
    # Ensure all files are written and named correctly by FileSplitter class method get_block_filenames()
    assert set([os.path.basename(f) for f in splitter.get_block_filenames()]) == set(filenames[:-1])
    
def test_NWayMerge_select():
    choices = ["a", "b", None, "c"]  # The last element simulates an empty file after closing and reading lines.
    min_index = NWayMerge().select(choices) == 2
    
def test_FilesArray_refresh():
    files = FilesArray([open("testfile", 'w'), open("emptyfile", 'w')])
    assert not files.refresh() and len(files.buffers[0]) > ""
    
def test_FileMerger_merge_single_blocks():
    merger = FileMerger(NWayMerge())
    filenames = ["file1", "file2"]
    buffer_size = 5
    filename = "_".join(filenames) + ".out"
    
    files[0].write("line1\n")
    os.close(files[0])
    with open("emptyfile", 'w') as f: pass # Ensure file2 is empty for the test case of merging two non-empty blocks into one, where after FileMerger finishes first block will be closed and become an "empty" buffer in FilesArray. 
    
    files[1].write("line2\n")
    outfile_content = "" # This line is needed to initialize the variable for comparison later on. In real tests we should open this file as a non-buffered output stream, but here mocking it with an empty string because of pytest's limitations regarding temporary files in memory (we can not write into stdout).
    
    merger.merge(filenames, filename, buffer_size)
    
    assert outfile_content == "line1\n" + "\n" * 3 # The output file contains the contents of 'file2' followed by three newlines to simulate an empty block that should be skipped due to being closed and read as such. Then, it adds a newline for separating lines from different original files in input data which was part of FileMerger implementation logic according provided source code (i+1).
    
def test_ExternalSort(): 
    sorter = ExternalSort(6) # block size is set to ensure we can create enough blocks. For the purpose of this example, let's assume that our mock data will fit into a single memory buffer with some extra room for file operations and error handling within FileSplitter class methods in real tests but not too large as it might cause timeout or resource exhaustion during testing (real-world scenario).
    sorter.sort("testfile") # Assuming "testfile" is already created by the test environment setup before running this specific test, mimicking file sorting operation with no key provided to use internal Python sort order which should hit line 24 in src/external_sort.py under normal circumstances when external memory blocks are split and sorted (mocked).
    
    # Ensure after merging back the original data sequence is restored, assuming testdata