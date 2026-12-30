package com.jk.explore.problems.leetcode.p0706.v1;

import java.util.Arrays;

public class DesignHashMap {

    private final int[] values = new int[1_000_001];

    public DesignHashMap() {
        Arrays.fill(values, -1);
    }

    public void put(int key, int value) {
        values[key] = value;
    }

    public int get(int key) {
        return values[key];
    }

    public void remove(int key) {
        values[key] = -1;
    }
}
