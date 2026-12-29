package com.jk.explore.problems.leetcode.p1749.v2;

import java.util.*;

public class MaximumAbsoluteSum {

    public int maxAbsoluteSum(int[] nums) {
        int high = 0, low = 0, best = 0;
        for (int x : nums) {
            high = Math.max(0, high + x);
            low = Math.min(0, low + x);
            best = Math.max(best, Math.max(high, -low));
        }
        return best;
    }
}
