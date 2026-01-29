from src.circle_sort import *

def test_circle_sort_1():
    circle_sort([0, 5, 3, 2, 2])
    assert sorted(circle_sort([0, 5, 3, 2, 2])) == [0, 2, 2, 3, 5]

def test_circle_sort_2():
    circle_sort([])
    assert sorted(circle_sort([])) == []

def test_circle_sort_3():
    circle_sort([-2, 5, 0, -45])
    assert sorted(circle_sort([-2, 5, 0, -45])) == [-45, -2, 0, 5]

def test_circle_sort_4():
    circle_sort([1, 2, 3, 4, 5])
    assert sorted(circle_sort([1, 2, 3, 4, 5])) == [1, 2, 3, 4, 5]

def test_circle_sort_5():
    from collections import namedtuple
    Circle = namedtuple('Circle', 'a b')
    circle_sort([Circle(5, 4), Circle(3, 2), Circle(1, 0)])
    assert sorted(circle_sort([Circle(5, 4), Circle(3, 2), Circle(1, 0)])) == [
        Circle(1, 0),
        Circle(2, 3),
        Circle(4, 5),
    ]

def test_circle_sort_6():
    circle_sort([10, 9, 8, 7, 6])
    assert sorted(circle_sort([10, 9, 8, 7, 6])) == [6, 7, 8, 9, 10]

def test_circle_sort_7():
    from collections import namedtuple
    Circle = namedtuple('Circle', 'a b')
    circle_sort([Circle(2, 1), Circle(4, 3)])
    assert sorted(circle_sort([Circle(2, 1), Circle(4, 3)])) == [Circle(1, 2),
                                                                    Circle(3, 4)]

def test_circle_sort_8():
    from collections import namedtuple
    Circle = namedtuple('Circle', 'a b')
    circle_sort([Circle(-10, -9)])
    assert sorted(circle_sort([Circle(-10, -9)])) == [Circle(-9, -10)]

def test_circle_sort_9():
    from collections import namedtuple
    Circle = namedtuple('Circle', 'a b')
    circle_sort([Circle(2, 3), Circle(1, 4)])
    assert sorted(circle_sort([Circle(2, 3), Circle(1, 4)])) == [
        Circle(1, 4),
        Circle(2, 3),
    ]