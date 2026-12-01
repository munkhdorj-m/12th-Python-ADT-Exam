# ADT Exam (A Level)

**Rules**

- Write each function in its own box. Do not change the function names or parameters.
- Functions **return** their answer — do not print.
- The global arrays and pointers below are already written for you (shared code).
  Every function that changes them needs a `global` line, for example:
  `global Stack, TopOfStack`
- Do **not** use `.append()`, `.pop()`, `.insert()` or `.remove()` on the ADT arrays.
  Move the pointers and use the array index.
- Each exercise is marked on its own. The tests set up the arrays themselves, so
  your other functions do not affect the marks for this one.
- Total: **36 marks**.

**Shared code (already written)**

    Stack       → 10 elements, all -1          TopOfStack  = -1
    Queue       → 5 elements, all -1           HeadPointer = -1
                                               TailPointer = -1
                                               NumberItems = 0
    LinkedList  → 10 nodes, each [Data, Pointer]
                  node i points to i + 1, the last node points to -1
                                               FirstNode   = -1
                                               FirstEmpty  = 0

- Stack: `TopOfStack` is the index of the top item. `-1` means empty.
- Circular queue: `HeadPointer` is the front item, `TailPointer` is the back item,
  `NumberItems` is how many items are in the queue. When a pointer goes past
  index 4 it wraps around to 0. Empty queue → `-1`, `-1`, `0`.
- Linked list: a pointer of `-1` means "points to nothing". `FirstNode` is the
  start of the linked list, `FirstEmpty` is the start of the free list.

**Example linked list (used by Search and Delete)**

    Index   Data   Pointer
      0      25       3
      1      -1       5
      2      10       0      ← FirstNode = 2
      3      40       6
      4      -1       1      ← FirstEmpty = 4
      5      -1       7
      6      55      -1
      7      -1       8
      8      77       9      (old data — this node is in the free list)
      9      -1      -1

    Linked list:  2 → 0 → 3 → 6              10, 25, 40, 55
    Free list:    4 → 1 → 5 → 7 → 8 → 9

---

## Exercise 1 – Push

**[3 marks]**

Write the function `Push(Item)`.

- Adds `Item` to the top of the stack.
- Returns `True` if the item was added.
- Returns `False` if the stack is full (and changes nothing).

**Example:**

    Before:  Stack = [5, 6, 7, -1, -1, -1, -1, -1, -1, -1]    TopOfStack = 2

    Push(8)  →  returns True

    After:   Stack = [5, 6, 7, 8, -1, -1, -1, -1, -1, -1]     TopOfStack = 3

---

## Exercise 2 – Pop

**[3 marks]**

Write the function `Pop()`.

- Removes the top item from the stack and returns it.
- Returns `-1` if the stack is empty.
- The array must still have 10 elements.

**Example:**

    Before:  Stack = [10, 20, 30, -1, -1, -1, -1, -1, -1, -1]    TopOfStack = 2

    Pop()  →  returns 30

    After:   TopOfStack = 1

---

## Exercise 3 – Enqueue

**[6 marks]**

Write the function `Enqueue(Data)` for the **circular** queue.

- Adds `Data` to the back of the queue and returns `True`.
- If the queue was empty, `HeadPointer` and `TailPointer` both become `0`.
- When `TailPointer` goes past index 4, it wraps around to `0`.
- Returns `False` if the queue is full (and changes nothing).

**Example:**

    Before:  Queue = [10, 20, 30, 40, 50]
             HeadPointer = 2    TailPointer = 4    NumberItems = 3

    Enqueue(60)  →  returns True

    After:   Queue = [60, 20, 30, 40, 50]
             HeadPointer = 2    TailPointer = 0    NumberItems = 4

---

## Exercise 4 – Dequeue

**[8 marks]**

Write the function `Dequeue()` for the **circular** queue.

- Removes the item at the front of the queue and returns it.
- When `HeadPointer` goes past index 4, it wraps around to `0`.
- If the queue becomes empty, `HeadPointer` and `TailPointer` are both set to `-1`.
- Returns `-1` if the queue is empty.

**Example:**

    Before:  Queue = [60, 70, 30, 40, 50]
             HeadPointer = 4    TailPointer = 1    NumberItems = 3

    Dequeue()  →  returns 50

    After:   HeadPointer = 0    TailPointer = 1    NumberItems = 2

---

## Exercise 5 – Search

**[6 marks]**

Write the function `Search(Item)` for the linked list.

- Follows the pointers from `FirstNode`.
- Returns the **index** of the node that holds `Item`.
- Returns `-1` if `Item` is not in the linked list.
- Does not change the linked list.

**Example (the example linked list):**

    Search(40)  →  returns 3
    Search(77)  →  returns -1     (node 8 is in the free list, not the linked list)

---

## Exercise 6 – Delete

**[10 marks]**

Write the function `Delete(Item)` for the linked list.

- Removes the **first** node that holds `Item` from the linked list.
- The deleted node goes to the **front** of the free list: its data becomes `-1`,
  it points to the old `FirstEmpty`, and it becomes the new `FirstEmpty`.
- Returns `True` if the item was deleted.
- Returns `False` if `Item` is not in the linked list (and changes nothing).

**Example (the example linked list):**

    Delete(40)  →  returns True

    Index   Data   Pointer
      0      25       6      ← skips over node 3
      3      -1       4      ← deleted node, now FirstEmpty = 3

    Linked list:  2 → 0 → 6              10, 25, 55
    Free list:    3 → 4 → 1 → 5 → 7 → 8 → 9
