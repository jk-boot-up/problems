package com.jk.explore.problems.leetcode.p2439.v2;

import java.util.*;

public class MinimizeMaximum {

    public int minimizeArrayValue(int[] nums) {
        long sum = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            best = Math.max(best, (sum + i) / (i + 1));
        }
        return (int) best;
    }
}
