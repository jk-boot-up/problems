package com.jk.explore.problems.leetcode.p0160.v1;

import java.util.*;

public class IntersectionOfTwoLists {

    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        MyHashSet<ListNode> seen = new MyHashSet<>();
        for (ListNode node = headA; node != null; node = node.next) seen.add(node);
        for (ListNode node = headB; node != null; node = node.next) if (seen.contains(node)) return node;
        return null;
    }
}
