package com.jk.explore.problems.leetcode.p2680.v2;

import java.util.*;

public class MaximumOr {

    public long maximumOr(int[] nums, int k) {
        long all = 0, twice = 0, best = 0;
        for (int x : nums) {
            twice |= all & x;
            all |= x;
        }
        for (long x : nums) best = Math.max(best, twice | all ^ x | x << k);
        return best;
    }
}
