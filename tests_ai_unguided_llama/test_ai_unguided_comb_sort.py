from src.comb_sort import *

def test_comb_sort():
    def test_empty_list():
        assert comb_sort([]) == []

    def test_single_element_list():
        assert comb_sort([5]) == [5]

    def test_already_sorted_list():
        assert comb_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_unsorted_list():
        assert comb_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]
        assert comb_sort([99, 45, -7, 8, 2, 0, -15, 3]) == [-15, -7, 0, 2, 3, 8, 45, 99]

    def test_duplicated_elements():
        assert comb_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]
        assert comb_sort([99, 45, -7, 8, 2, 2, 0, -15, 3]) == [-15, -7, 0, 2, 2, 3, 8, 45, 99]

    def test_negative_numbers():
        assert comb_sort([0, -5, 3, -2, -2]) == [-5, -2, -2, 3, 0]
        assert comb_sort([-99, 45, -7, 8, -2, 0, -15, 3]) == [-99, -25, -15, -7, -2, 0, 3, 8, 45]

    def test_non_numeric_input():
        with pytest.raises(TypeError):
            comb_sort(['apple', 'banana', 'cherry'])

def test_comb_sort_shrink_factor():
    def test_too_low_shrink_factor():
        data = [5, 4, 3, 2]
        result = comb_sort(data)
        assert result == [2, 3, 4, 5]

    def test_too_high_shrink_factor():
        data = [5, 4, 3, 2]
        result = comb_sort(data, shrink_factor=0.1)
        assert result == [5, 4, 3, 2]

    def test_correct_shrink_factor():
        data = [5, 4, 3, 2]
        result = comb_sort(data)
        assert result == [2, 3, 4, 5]

def test_comb_sort_gap():
    def test_too_low_gap():
        data = [5, 4, 3, 2]
        result = comb_sort(data, gap=1)
        assert result == [2, 3, 4, 5]

    def test_too_high_gap():
        data = [5, 4, 3, 2]
        result = comb_sort(data, gap=len(data))
        assert result == [2, 3, 4, 5]

def test_comb_sort_input_type():
    with pytest.raises(TypeError):
        comb_sort('hello')

def test_comb_sort_input_length_zero():
    with pytest.raises(ValueError):
        comb_sort([])

test_comb_sort()