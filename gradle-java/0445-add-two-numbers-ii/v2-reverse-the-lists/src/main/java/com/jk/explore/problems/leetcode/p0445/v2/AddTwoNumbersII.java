package com.jk.explore.problems.leetcode.p0445.v2;

import java.util.*;

public class AddTwoNumbersII {

    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode a = reverse(l1), b = reverse(l2), result = null;
        int carry = 0;
        while (a != null || b != null || carry > 0) {
            if (a != null) {
                carry += a.val;
                a = a.next;
            }
            if (b != null) {
                carry += b.val;
                b = b.next;
            }
            result = new ListNode(carry % 10, result);
            carry /= 10;
        }
        return result;
    }

    private ListNode reverse(ListNode node) {
        ListNode before = null;
        while (node != null) {
            ListNode next = node.next;
            node.next = before;
            before = node;
            node = next;
        }
        return before;
    }
}
