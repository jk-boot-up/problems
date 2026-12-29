package com.jk.explore.problems.leetcode.p0622.v1;

import java.util.*;

public class MyCircularQueue {

    private static class Node {
        final int value;
        Node next;

        Node(int value) {
            this.value = value;
        }
    }

    private final int capacity;
    private Node head, tail;
    private int size;

    public MyCircularQueue(int k) {
        capacity = k;
    }

    public boolean enQueue(int value) {
        if (isFull()) return false;
        Node node = new Node(value);
        if (size++ == 0) head = node;
        else tail.next = node;
        tail = node;
        return true;
    }

    public boolean deQueue() {
        if (isEmpty()) return false;
        head = head.next;
        size--;
        return true;
    }

    public int Front() {
        return isEmpty() ? -1 : head.value;
    }

    public int Rear() {
        return isEmpty() ? -1 : tail.value;
    }

    public boolean isEmpty() {
        return size == 0;
    }

    public boolean isFull() {
        return size == capacity;
    }
}
