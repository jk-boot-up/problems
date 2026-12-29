package com.jk.explore.problems.leetcode.p3217.v1;

import java.util.*;

public class DeleteNodesInArray {

    public ListNode modifiedList(int[] nums, ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode node = dummy; node.next != null; ) {
            boolean found = false;
            for (int x : nums) found |= x == node.next.val;
            if (found) node.next = node.next.next;
            else node = node.next;
        }
        return dummy.next;
    }
}
