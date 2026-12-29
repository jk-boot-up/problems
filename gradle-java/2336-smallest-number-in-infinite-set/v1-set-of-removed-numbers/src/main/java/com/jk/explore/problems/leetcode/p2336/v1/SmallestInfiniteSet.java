package com.jk.explore.problems.leetcode.p2336.v1;

import java.util.*;

public class SmallestInfiniteSet {

    private final MyHashSet<Integer> removed = new MyHashSet<>();

    public int popSmallest() {
        int x = 1;
        while (!removed.add(x)) x++;
        return x;
    }

    public void addBack(int num) {
        removed.remove(num);
    }
}
