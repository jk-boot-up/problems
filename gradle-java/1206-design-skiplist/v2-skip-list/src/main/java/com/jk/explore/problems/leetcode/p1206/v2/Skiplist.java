package com.jk.explore.problems.leetcode.p1206.v2;

import java.util.Random;

public class Skiplist {

    private static final int LEVELS = 16;

    private static class Node {
        final int val;
        final Node[] next;

        Node(int val, int height) {
            this.val = val;
            next = new Node[height];
        }
    }

    private final Node head = new Node(-1, LEVELS);
    private final Random random = new Random();

    public Skiplist() {
    }

    /** On every level, the last node with a value smaller than num. */
    private Node[] before(int num) {
        Node[] path = new Node[LEVELS];
        Node at = head;
        for (int l = LEVELS - 1; l >= 0; l--) {
            while (at.next[l] != null && at.next[l].val < num) at = at.next[l];
            path[l] = at;
        }
        return path;
    }

    public boolean search(int target) {
        Node n = before(target)[0].next[0];
        return n != null && n.val == target;
    }

    public void add(int num) {
        Node[] path = before(num);
        int height = 1;
        while (height < LEVELS && random.nextBoolean()) height++;
        Node n = new Node(num, height);
        for (int l = 0; l < height; l++) {
            n.next[l] = path[l].next[l];
            path[l].next[l] = n;
        }
    }

    public boolean erase(int num) {
        Node[] path = before(num);
        Node n = path[0].next[0];
        if (n == null || n.val != num) return false;
        for (int l = 0; l < n.next.length; l++) path[l].next[l] = n.next[l];
        return true;
    }
}
