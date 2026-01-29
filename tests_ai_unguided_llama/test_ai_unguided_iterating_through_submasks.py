from src.iterating_through_submasks import *

def test_list_of_submasks():
    def test_mask_1():
        result = list_of_submasks(3)
        assert len(result) == 4
        assert set(result).issubset({0, 1, 2, 3})

    def test_mask_2():
        result = list_of_submasks(7)
        assert len(result) == 8
        assert set(result).issubset({0, 1, 2, 4, 5, 6, 7})

    def test_single_bit_mask():
        result = list_of_submasks(1)
        assert len(result) == 2
        assert set(result).issubset({0, 1})

    def test_empty_input():
        with pytest.raises(AssertionError):
            list_of_submasks(-5)

    test_mask_1()
    test_mask_2()
    test_single_bit_mask()
    test_empty_input()