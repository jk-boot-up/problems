package com.jk.explore.problems.leetcode.p0460.v1;

import java.util.*;

public class LFUCache {

    private final int capacity;
    private final MyHashMap<Integer, int[]> map = new MyHashMap<>(); // key -> {value, count, last use}
    private int clock;

    public LFUCache(int capacity) {
        this.capacity = capacity;
    }

    public int get(int key) {
        int[] e = map.get(key);
        if (e == null) return -1;
        e[1]++;
        e[2] = ++clock;
        return e[0];
    }

    public void put(int key, int value) {
        int[] e = map.get(key);
        if (e != null) {
            e[0] = value;
            e[1]++;
            e[2] = ++clock;
            return;
        }
        if (map.size() == capacity) {
            int victim = -1;
            int[] worst = null;
            for (int k : map.keys()) {
                int[] c = map.get(k);
                if (worst == null || c[1] < worst[1] || c[1] == worst[1] && c[2] < worst[2]) {
                    worst = c;
                    victim = k;
                }
            }
            map.remove(victim);
        }
        map.put(key, new int[]{value, 1, ++clock});
    }
}
