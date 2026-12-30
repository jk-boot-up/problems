package com.jk.explore.problems.leetcode.p2817.v2;

import java.util.List;
import java.util.TreeSet;

public class MinDifferenceWithDistance {

    public int minAbsoluteDifference(List<Integer> nums, int x) {
        TreeSet<Integer> allowed = new TreeSet<>();
        int best = Integer.MAX_VALUE;
        for (int i = x; i < nums.size(); i++) {
            allowed.add(nums.get(i - x));
            int v = nums.get(i);
            Integer below = allowed.floor(v), above = allowed.ceiling(v);
            if (below != null) best = Math.min(best, v - below);
            if (above != null) best = Math.min(best, above - v);
        }
        return best;
    }
}
