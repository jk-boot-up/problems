package com.jk.explore.problems.leetcode.p0002.v1;

import java.util.*;

public class AddTwoNumbers {

    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        String sum = number(l1).add(number(l2)).toString();
        ListNode head = null;
        for (char c : sum.toCharArray()) {
            ListNode node = new ListNode(c - '0');
            node.next = head;
            head = node;
        }
        return head;
    }

    private java.math.BigInteger number(ListNode list) {
        StringBuilder digits = new StringBuilder();
        for (; list != null; list = list.next) digits.append(list.val);
        return new java.math.BigInteger(digits.reverse().toString());
    }
}
