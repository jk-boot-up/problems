package com.jk.explore.problems.leetcode.p2441.v3;

import java.util.*;

public class LargestWithNegative {

    public int findMaxK(int[] nums) {
        MyHashSet<Integer> seen = new MyHashSet<>();
        int best = -1;
        for (int x : nums) {
            if (seen.contains(-x)) best = Math.max(best, Math.abs(x));
            seen.add(x);
        }
        return best;
    }
}
