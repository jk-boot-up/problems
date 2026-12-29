package com.jk.explore.problems.leetcode.p3217.v2;

import java.util.*;

public class DeleteNodesInArray {

    public ListNode modifiedList(int[] nums, ListNode head) {
        MyHashSet<Integer> remove = new MyHashSet<>();
        for (int x : nums) remove.add(x);
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        for (ListNode node = dummy; node.next != null; ) {
            if (remove.contains(node.next.val)) node.next = node.next.next;
            else node = node.next;
        }
        return dummy.next;
    }
}
