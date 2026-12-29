package com.jk.explore.problems.leetcode.p0460.v2;

import java.util.*;

public class LFUCache {

    private static class Node {
        int key, value, freq = 1;
        Node prev, next;

        Node(int key, int value) {
            this.key = key;
            this.value = value;
        }
    }

    private static class Bucket {
        final Node head = new Node(0, 0), tail = new Node(0, 0);
        int size;

        Bucket() {
            head.next = tail;
            tail.prev = head;
        }

        void addFirst(Node n) {
            n.next = head.next;
            n.prev = head;
            head.next.prev = n;
            head.next = n;
            size++;
        }

        void remove(Node n) {
            n.prev.next = n.next;
            n.next.prev = n.prev;
            size--;
        }
    }

    private final int capacity;
    private final MyHashMap<Integer, Node> nodes = new MyHashMap<>();
    private final MyHashMap<Integer, Bucket> buckets = new MyHashMap<>();
    private int minFreq;

    public LFUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        Node n = nodes.get(key);
        if (n == null) return -1;
        touch(n);
        return n.value;
    }

    public void put(int key, int value) {
        Node n = nodes.get(key);
        if (n != null) {
            n.value = value;
            touch(n);
            return;
        }
        if (nodes.size() == capacity) {
            Bucket b = buckets.get(minFreq);
            Node victim = b.tail.prev;
            b.remove(victim);
            nodes.remove(victim.key);
        }
        n = new Node(key, value);
        nodes.put(key, n);
        buckets.computeIfAbsent(1, f -> new Bucket()).addFirst(n);
        minFreq = 1;
    }

    private void touch(Node n) {
        Bucket b = buckets.get(n.freq);
        b.remove(n);
        if (b.size == 0 && minFreq == n.freq) minFreq++;
        n.freq++;
        buckets.computeIfAbsent(n.freq, f -> new Bucket()).addFirst(n);
    }
}
