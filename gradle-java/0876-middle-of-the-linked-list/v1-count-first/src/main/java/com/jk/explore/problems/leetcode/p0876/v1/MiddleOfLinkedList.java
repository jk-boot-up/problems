package com.jk.explore.problems.leetcode.p0876.v1;

import java.util.*;

public class MiddleOfLinkedList {

    public ListNode middleNode(ListNode head) {
        int n = 0;
        for (ListNode node = head; node != null; node = node.next) n++;
        ListNode middle = head;
        for (int i = 0; i < n / 2; i++) middle = middle.next;
        return middle;
    }
}
