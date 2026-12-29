package com.jk.explore.problems.leetcode.p0430.v2;

import java.util.*;

public class FlattenMultilevelList {

    static class Node {
        int val;
        Node prev, next, child;

        Node(int val) {
            this.val = val;
        }
    }

    public Node flatten(Node head) {
        for (Node at = head; at != null; at = at.next) {
            if (at.child == null) continue;
            Node tail = at.child;
            while (tail.next != null) tail = tail.next;
            tail.next = at.next;
            if (at.next != null) at.next.prev = tail;
            at.next = at.child;
            at.child.prev = at;
            at.child = null;
        }
        return head;
    }
}
