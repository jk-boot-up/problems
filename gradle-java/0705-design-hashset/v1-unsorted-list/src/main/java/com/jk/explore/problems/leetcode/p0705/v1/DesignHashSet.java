package com.jk.explore.problems.leetcode.p0705.v1;

import java.util.Arrays;

public class DesignHashSet {

    private int[] keys = new int[16];
    private int size;

    public void add(int key) {
        if (find(key) >= 0) return;
        if (size == keys.length) keys = Arrays.copyOf(keys, 2 * size);
        keys[size++] = key;
    }

    public void remove(int key) {
        int i = find(key);
        if (i >= 0) keys[i] = keys[--size];
    }

    public boolean contains(int key) {
        return find(key) >= 0;
    }

    private int find(int key) {
        int i = size - 1;
        while (i >= 0 && keys[i] != key) i--;
        return i;
    }
}
