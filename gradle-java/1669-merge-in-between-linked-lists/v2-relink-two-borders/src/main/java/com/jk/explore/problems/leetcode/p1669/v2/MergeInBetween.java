package com.jk.explore.problems.leetcode.p1669.v2;

import java.util.*;

public class MergeInBetween {

    public ListNode mergeInBetween(ListNode list1, int a, int b, ListNode list2) {
        ListNode before = list1;
        for (int i = 1; i < a; i++) before = before.next;
        ListNode after = before;
        for (int i = a - 1; i <= b; i++) after = after.next;
        before.next = list2;
        ListNode tail = list2;
        while (tail.next != null) tail = tail.next;
        tail.next = after;
        return list1;
    }
}
