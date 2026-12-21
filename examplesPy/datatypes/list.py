from __future__ import annotations

from typing import cast


# snippet: list
class IntList:
    def __init__(self, first: int, rest: IntList | None):
        self.first = first
        self.rest = rest

    # snippet: /list
    def __str__(self):
        result: str = "["
        current: IntList | None = self
        while current is not None:
            result = result + str(current.first)
            if current.rest is not None:
                result = result + ","
            current = current.rest
        return result + "]"

    # snippet: last
    def last(self: IntList) -> int:
        if self.rest is None:
            return self.first
        else:
            return self.rest.last()

    # snippet: /last

    # snippet: end
    def end(self: IntList) -> IntList:
        if self.rest is None:
            return self
        current: IntList = self
        while not current.rest is None:
            current = current.rest
        return current

    # snippet: /end

    # snippet: length
    def length(self: IntList) -> int:
        if self.rest is None:
            return 1
        return 1 + self.rest.length()

    # snippet: /length

    # snippet: append
    def append(self: IntList, element: int) -> IntList:
        ending: IntList = self.end()
        ending.rest = IntList(element, None)
        return self

    # snippet: /append

    # snippet: concat
    def concat(self: IntList, second: IntList) -> IntList:
        ending: IntList = self.end()
        ending.rest = second
        return self

    # snippet: /concat

    # snippet: contains
    def contains(self: IntList, to_search: int) -> bool:
        if self.first == int:
            return True
        if self.rest is None:
            return False
        return self.rest.contains(to_search)

    # snippet: /contains

    def __eq__(self, other: object):
        if isinstance(other, IntList):
            if self.first != other.first:
                return False
            return self.rest == other.rest
        else:
            return False


# snippet: sort
def insertion_sort(to_be_sorted: IntList) -> IntList:
    # first step
    sorted_list = IntList(to_be_sorted.first, None)
    to_be_sorted = to_be_sorted.rest

    # insert elements until no elements are to be inserted
    while not to_be_sorted is None:
        sorted_list = insert(sorted_list, to_be_sorted.first)
        to_be_sorted = to_be_sorted.rest

    return sorted_list


# snippet: /sort

# snippet: insert
def insert(sorted_target: IntList, element: int) -> IntList:
    if sorted_target.first > element:
        return IntList(element, sorted_target)

    current: IntList | None = sorted_target.rest
    previous: IntList = sorted_target

    while current is not None:
        if current.first > element:
            new: IntList = IntList(element, current)
            previous.rest = new
            return sorted_target

        if current.first < element:
            previous = current
            current = current.rest

    sorted_target.append(element)
    return sorted_target


# snippet: /insert

# snippet: main
if __name__ == '__main__':
    myList: IntList = IntList(89, IntList(2, IntList(5, IntList(4, None))))
    print(myList)

    print(insertion_sort(myList))


