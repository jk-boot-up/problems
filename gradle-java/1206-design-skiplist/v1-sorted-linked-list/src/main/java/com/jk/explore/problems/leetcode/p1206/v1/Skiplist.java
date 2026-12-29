package com.jk.explore.problems.leetcode.p1206.v1;

import java.util.*;

public class Skiplist {

    private static class Node {
        final int val;
        Node next;

        Node(int val, Node next) {
            this.val = val;
            this.next = next;
        }
    }

    private final Node head = new Node(-1, null);

    public Skiplist() {
    }

    private Node before(int num) {
        Node at = head;
        while (at.next != null && at.next.val < num) at = at.next;
        return at;
    }

    public boolean search(int target) {
        Node p = before(target);
        return p.next != null && p.next.val == target;
    }

    public void add(int num) {
        Node p = before(num);
        p.next = new Node(num, p.next);
    }

    public boolean erase(int num) {
        Node p = before(num);
        if (p.next == null || p.next.val != num) return false;
        p.next = p.next.next;
        return true;
    }
}
