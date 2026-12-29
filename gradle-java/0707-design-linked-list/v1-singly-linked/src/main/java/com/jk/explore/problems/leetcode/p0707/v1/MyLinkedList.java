package com.jk.explore.problems.leetcode.p0707.v1;

import java.util.*;

public class MyLinkedList {

    private static class Node {
        final int val;
        Node next;

        Node(int val, Node next) {
            this.val = val;
            this.next = next;
        }
    }

    private final Node start = new Node(0, null);
    private int size;

    public MyLinkedList() {
    }

    public int get(int index) {
        return index < 0 || index >= size ? -1 : before(index).next.val;
    }

    public void addAtHead(int val) {
        addAtIndex(0, val);
    }

    public void addAtTail(int val) {
        addAtIndex(size, val);
    }

    public void addAtIndex(int index, int val) {
        if (index > size) return;
        Node b = before(index);
        b.next = new Node(val, b.next);
        size++;
    }

    public void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node b = before(index);
        b.next = b.next.next;
        size--;
    }

    private Node before(int index) {
        Node n = start;
        while (index-- > 0) n = n.next;
        return n;
    }
}
