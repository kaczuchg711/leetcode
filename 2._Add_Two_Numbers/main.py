import logging
from typing import Optional, List
import doctest

# Definition for singly-linked list.


# Assuming ListNode is defined somewhere, or you are using lists for now.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

import sys
def addTwoNumbers(l1:[ListNode], l2:[ListNode]):
    """
    >>> addTwoNumbers(ListNode(2,ListNode(4,ListNode(3))),ListNode(5,ListNode(6,ListNode(4))))
    [7, 0, 8]
    # >>> addTwoNumbers([0],[0])
    # [0]
    # >>> addTwoNumbers([9,9,9,9,9,9,9],[9,9,9,9])
    # [8, 9, 9, 9, 0, 0, 0, 1]
    """

    l1 = [i.val for i in l1]
    l1 = l1[::-1]
    l2 = l2[::-1]
    tens = 10 ** (len(l1)-1)
    number1 = int()
    for i in l1:
        number1 += i * tens
        tens //= 10
    tens = 10 ** (len(l2)-1)
    number2 = int()
    for i in l2:
        number2 += i * tens
        tens //= 10

    number1 += number2
    a = str(number1)

    number1 = [int(digit) for digit in str(number1)]

    number1 = number1[::-1]
    return number1

# first = 0
# second = 0
# zeroes_to_add_f = len(l1)
# zeroes_to_add_s = len(l2)
# for n in l1:
#     first += n * zeroes_to_add_f
#     zeroes_to_add_f := 10
#
# for n in l2:
#     second += n * zeroes_to_add_s
#     zeroes_to_add_s := 10
#
# first += second
# zeroes_to_add_f = len(first)
#
# result = []
# for n in first:
#     second += n * zeroes_to_add_s
# zeroes_to_add_s := 10
#
