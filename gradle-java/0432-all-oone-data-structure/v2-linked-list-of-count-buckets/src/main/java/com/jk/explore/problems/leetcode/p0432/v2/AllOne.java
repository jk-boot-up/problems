package com.jk.explore.problems.leetcode.p0432.v2;

import java.util.ArrayList;
import java.util.List;

public class AllOne {

    private static class Bucket {
        final int count;
        final LinkedHashSetLike keys = new LinkedHashSetLike();
        Bucket prev, next;

        Bucket(int count) {
            this.count = count;
        }
    }

    /** A set that can hand out any one element in O(1): a list plus the position of each element. */
    private static class LinkedHashSetLike {
        final List<String> items = new ArrayList<>();
        final MyHashMap<String, Integer> at = new MyHashMap<>();

        void add(String s) {
            at.put(s, items.size());
            items.add(s);
        }

        void remove(String s) {
            int i = at.remove(s);
            String last = items.removeLast();
            if (i < items.size()) {
                items.set(i, last);
                at.put(last, i);
            }
        }
    }

    private final Bucket head = new Bucket(0), tail = new Bucket(Integer.MAX_VALUE);
    private final MyHashMap<String, Bucket> where = new MyHashMap<>();

    public AllOne() {
        head.next = tail;
        tail.prev = head;
    }

    public void inc(String key) {
        Bucket b = where.getOrDefault(key, head);
        move(key, b, b.next.count == b.count + 1 ? b.next : insertAfter(b, b.count + 1));
    }

    public void dec(String key) {
        Bucket b = where.get(key);
        if (b.count == 1) move(key, b, null);
        else move(key, b, b.prev.count == b.count - 1 ? b.prev : insertAfter(b.prev, b.count - 1));
    }

    public String getMaxKey() {
        return tail.prev == head ? "" : tail.prev.keys.items.getFirst();
    }

    public String getMinKey() {
        return head.next == tail ? "" : head.next.keys.items.getFirst();
    }

    private void move(String key, Bucket from, Bucket to) {
        if (to == null) where.remove(key);
        else {
            to.keys.add(key);
            where.put(key, to);
        }
        if (from == head) return;
        from.keys.remove(key);
        if (from.keys.items.isEmpty()) {
            from.prev.next = from.next;
            from.next.prev = from.prev;
        }
    }

    private Bucket insertAfter(Bucket left, int count) {
        Bucket b = new Bucket(count);
        b.prev = left;
        b.next = left.next;
        left.next.prev = b;
        left.next = b;
        return b;
    }
}
