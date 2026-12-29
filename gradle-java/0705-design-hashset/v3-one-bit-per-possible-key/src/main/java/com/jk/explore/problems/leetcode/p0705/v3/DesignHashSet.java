package com.jk.explore.problems.leetcode.p0705.v3;

import java.util.*;

public class DesignHashSet {

    private final long[] bits = new long[1_000_001 / 64 + 1];

    public void add(int key) {
        bits[key / 64] |= 1L << key % 64;
    }

    public void remove(int key) {
        bits[key / 64] &= ~(1L << key % 64);
    }

    public boolean contains(int key) {
        return (bits[key / 64] >> key % 64 & 1) == 1;
    }
}
