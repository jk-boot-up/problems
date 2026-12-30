package com.jk.explore.problems.leetcode.p0430.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class FlattenMultilevelList {

    static class Node {
        int val;
        Node prev, next, child;

        Node(int val) {
            this.val = val;
        }
    }

    public Node flatten(Node head) {
        Deque<Node> stack = new ArrayDeque<>();
        if (head != null) stack.push(head);
        Node last = null;
        while (!stack.isEmpty()) {
            Node n = stack.pop();
            if (n.next != null) stack.push(n.next);
            if (n.child != null) stack.push(n.child);
            n.child = null;
            n.prev = last;
            if (last != null) last.next = n;
            last = n;
        }
        return head;
    }
}
