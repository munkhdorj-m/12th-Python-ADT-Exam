import importlib

import pytest

import assignment


@pytest.fixture
def a():
    return importlib.reload(assignment)


SAMPLE = [
    [25, 3],
    [-1, 5],
    [10, 0],
    [40, 6],
    [-1, 1],
    [-1, 7],
    [55, -1],
    [-1, 8],
    [77, 9],
    [-1, -1],
]


def set_stack(a, items, top):
    a.Stack = []
    for item in items:
        a.Stack.append(item)
    while len(a.Stack) < 10:
        a.Stack.append(-1)
    a.TopOfStack = top


def set_queue(a, items, head, tail, number):
    a.Queue = []
    for item in items:
        a.Queue.append(item)
    while len(a.Queue) < 5:
        a.Queue.append(-1)
    a.HeadPointer = head
    a.TailPointer = tail
    a.NumberItems = number


def queue_state(a):
    return [a.HeadPointer, a.TailPointer, a.NumberItems]


def set_list(a, nodes, first, empty):
    a.LinkedList = []
    for node in nodes:
        a.LinkedList.append([node[0], node[1]])
    a.FirstNode = first
    a.FirstEmpty = empty


def set_sample(a):
    set_list(a, SAMPLE, 2, 4)


def walk(a, start):
    indexes = []
    current = start
    steps = 0
    while current != -1 and steps < 20:
        indexes.append(current)
        current = a.LinkedList[current][1]
        steps = steps + 1
    return indexes


def data_in_list(a):
    values = []
    for index in walk(a, a.FirstNode):
        values.append(a.LinkedList[index][0])
    return values


def test_ex1_push_empty(a):
    assert a.Push(15) == True
    assert a.TopOfStack == 0
    assert a.Stack[0] == 15
    assert a.Push(27) == True
    assert a.TopOfStack == 1
    assert a.Stack[1] == 27
    assert len(a.Stack) == 10


def test_ex1_push_onto_items(a):
    set_stack(a, [5, 6, 7], 2)
    assert a.Push(8) == True
    assert a.TopOfStack == 3
    assert a.Stack[0:5] == [5, 6, 7, 8, -1]
    assert len(a.Stack) == 10


def test_ex1_push_when_full(a):
    set_stack(a, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 9)
    assert a.Push(99) == False
    assert a.TopOfStack == 9
    assert a.Stack == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def test_ex2_pop(a):
    set_stack(a, [10, 20, 30], 2)
    assert a.Pop() == 30
    assert a.TopOfStack == 1
    assert a.Pop() == 20
    assert a.Pop() == 10
    assert a.TopOfStack == -1


def test_ex2_pop_when_empty(a):
    assert a.Pop() == -1
    assert a.TopOfStack == -1
    set_stack(a, [10, 20], -1)
    assert a.Pop() == -1
    assert a.TopOfStack == -1


def test_ex2_pop_keeps_array_size(a):
    set_stack(a, [10, 20, 30, 40], 3)
    a.Pop()
    a.Pop()
    assert len(a.Stack) == 10
    assert a.TopOfStack == 1
    assert a.Stack[0] == 10
    assert a.Stack[1] == 20


def test_ex3_enqueue_empty(a):
    assert a.Enqueue(10) == True
    assert queue_state(a) == [0, 0, 1]
    assert a.Queue[0] == 10
    assert a.Enqueue(20) == True
    assert queue_state(a) == [0, 1, 2]
    assert a.Queue[1] == 20


def test_ex3_enqueue_wraps(a):
    set_queue(a, [10, 20, 30, 40, 50], 2, 4, 3)
    assert a.Enqueue(60) == True
    assert queue_state(a) == [2, 0, 4]
    assert a.Queue == [60, 20, 30, 40, 50]
    assert a.Enqueue(70) == True
    assert queue_state(a) == [2, 1, 5]
    assert a.Queue == [60, 70, 30, 40, 50]


def test_ex3_enqueue_when_full(a):
    set_queue(a, [60, 70, 30, 40, 50], 2, 1, 5)
    assert a.Enqueue(80) == False
    assert queue_state(a) == [2, 1, 5]
    assert a.Queue == [60, 70, 30, 40, 50]


def test_ex4_dequeue(a):
    set_queue(a, [10, 20, 30], 0, 2, 3)
    assert a.Dequeue() == 10
    assert queue_state(a) == [1, 2, 2]
    assert a.Dequeue() == 20
    assert queue_state(a) == [2, 2, 1]
    assert len(a.Queue) == 5


def test_ex4_dequeue_wraps(a):
    set_queue(a, [60, 70, 30, 40, 50], 4, 1, 3)
    assert a.Dequeue() == 50
    assert queue_state(a) == [0, 1, 2]
    assert a.Dequeue() == 60
    assert queue_state(a) == [1, 1, 1]


def test_ex4_last_item_resets(a):
    set_queue(a, [10, 20, 30], 2, 2, 1)
    assert a.Dequeue() == 30
    assert queue_state(a) == [-1, -1, 0]
    set_queue(a, [10, 20, 30, 40, 50], 4, 4, 1)
    assert a.Dequeue() == 50
    assert queue_state(a) == [-1, -1, 0]


def test_ex4_dequeue_when_empty(a):
    assert a.Dequeue() == -1
    assert queue_state(a) == [-1, -1, 0]


def test_ex5_search_found(a):
    set_sample(a)
    assert a.Search(10) == 2
    assert a.Search(25) == 0
    assert a.Search(40) == 3
    assert a.Search(55) == 6


def test_ex5_search_not_found(a):
    set_sample(a)
    assert a.Search(77) == -1
    assert a.Search(30) == -1
    assert a.Search(-1) == -1
    assert a.Search(10) == 2


def test_ex5_search_empty_list(a):
    assert a.Search(10) == -1
    set_sample(a)
    a.Search(55)
    a.Search(99)
    assert a.LinkedList == SAMPLE
    assert a.FirstNode == 2
    assert a.FirstEmpty == 4


def test_ex6_delete_middle(a):
    set_sample(a)
    assert a.Delete(40) == True
    assert a.LinkedList[0] == [25, 6]
    assert data_in_list(a) == [10, 25, 55]


def test_ex6_delete_first(a):
    set_sample(a)
    assert a.Delete(10) == True
    assert a.FirstNode == 0
    assert data_in_list(a) == [25, 40, 55]


def test_ex6_delete_last(a):
    set_sample(a)
    assert a.Delete(55) == True
    assert a.LinkedList[3] == [40, -1]
    assert data_in_list(a) == [10, 25, 40]


def test_ex6_not_found(a):
    set_sample(a)
    assert a.Delete(77) == False
    assert a.Delete(30) == False
    assert a.LinkedList == SAMPLE
    assert a.FirstNode == 2
    assert a.FirstEmpty == 4


def test_ex6_back_to_free_list(a):
    set_sample(a)
    a.Delete(40)
    assert a.LinkedList[3] == [-1, 4]
    assert a.FirstEmpty == 3
    assert walk(a, a.FirstEmpty) == [3, 4, 1, 5, 7, 8, 9]
