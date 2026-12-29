package com.jk.explore.problems.leetcode.p1800.v2;

import java.util.*;

public class MaximumAscendingSum {

    public int maxAscendingSum(int[] nums) {
        int sum = 0, best = 0, last = 0;
        for (int x : nums) {
            sum = x > last ? sum + x : x;
            best = Math.max(best, sum);
            last = x;
        }
        return best;
    }
}
