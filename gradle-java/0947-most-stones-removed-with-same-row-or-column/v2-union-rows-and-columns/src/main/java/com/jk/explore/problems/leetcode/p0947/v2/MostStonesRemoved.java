package com.jk.explore.problems.leetcode.p0947.v2;

import java.util.*;

public class MostStonesRemoved {

    private final MyHashMap<Integer, Integer> parent = new MyHashMap<>();
    private int groups;

    public int removeStones(int[][] stones) {
        parent.clear();
        groups = 0;
        for (int[] s : stones) {
            int a = find(s[0]), b = find(~s[1]); // ~column never equals a row
            if (a == b) continue;
            parent.put(a, b);
            groups--;
        }
        return stones.length - groups;
    }

    private int find(int x) {
        if (parent.putIfAbsent(x, x) == null) groups++;
        while (parent.get(x) != x) {
            parent.put(x, parent.get(parent.get(x)));
            x = parent.get(x);
        }
        return x;
    }
}
