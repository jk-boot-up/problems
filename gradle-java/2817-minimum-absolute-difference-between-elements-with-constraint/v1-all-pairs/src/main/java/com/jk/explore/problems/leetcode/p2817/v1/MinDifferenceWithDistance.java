package com.jk.explore.problems.leetcode.p2817.v1;

import java.util.List;

public class MinDifferenceWithDistance {

    public int minAbsoluteDifference(List<Integer> nums, int x) {
        int best = Integer.MAX_VALUE;
        int[] a = nums.stream().mapToInt(Integer::intValue).toArray();
        for (int i = 0; i < a.length; i++)
            for (int j = i + x; j < a.length; j++) best = Math.min(best, Math.abs(a[i] - a[j]));
        return best;
    }
}
