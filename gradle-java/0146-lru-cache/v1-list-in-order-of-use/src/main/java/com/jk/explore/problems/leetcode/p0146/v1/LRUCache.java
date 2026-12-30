package com.jk.explore.problems.leetcode.p0146.v1;

import java.util.ArrayList;
import java.util.List;

public class LRUCache {

    private final int capacity;
    private final List<int[]> entries = new ArrayList<>(); // {key, value}, most recently used last

    public LRUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        int[] entry = take(key);
        if (entry == null) return -1;
        entries.add(entry);
        return entry[1];
    }

    public void put(int key, int value) {
        take(key);
        entries.add(new int[]{key, value});
        if (entries.size() > capacity) entries.removeFirst();
    }

    private int[] take(int key) {
        for (int i = 0; i < entries.size(); i++) if (entries.get(i)[0] == key) return entries.remove(i);
        return null;
    }
}
