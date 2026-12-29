package com.jk.explore.problems.leetcode.p0707.v2;

import java.util.*;

public class MyLinkedList {

    private static class Node {
        int val;
        Node prev, next;
    }

    private final Node first = new Node(), last = new Node();
    private int size;

    public MyLinkedList() {
        first.next = last;
        last.prev = first;
    }

    public int get(int index) {
        return index < 0 || index >= size ? -1 : node(index).val;
    }

    public void addAtHead(int val) {
        addAtIndex(0, val);
    }

    public void addAtTail(int val) {
        addAtIndex(size, val);
    }

    public void addAtIndex(int index, int val) {
        if (index > size) return;
        Node after = node(index), n = new Node();
        n.val = val;
        n.prev = after.prev;
        n.next = after;
        after.prev.next = n;
        after.prev = n;
        size++;
    }

    public void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node n = node(index);
        n.prev.next = n.next;
        n.next.prev = n.prev;
        size--;
    }

    private Node node(int index) {
        Node n;
        if (index < size / 2) {
            n = first.next;
            while (index-- > 0) n = n.next;
        } else {
            n = last;
            while (index++ < size) n = n.prev;
        }
        return n;
    }
}
