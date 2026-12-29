package com.jk.explore.problems.leetcode.p0532.v2;

import java.util.*;

public class KDiffPairs {

    public int findPairs(int[] nums, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : nums) count.merge(x, 1, Integer::sum);
        int pairs = 0;
        for (int x : count.keys()) if (k == 0 ? count.get(x) > 1 : count.containsKey(x + k)) pairs++;
        return pairs;
    }
}
