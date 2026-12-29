package com.jk.explore.problems.leetcode.p2016.v2;

import java.util.*;

public class MaximumIncrease {

    public int maximumDifference(int[] nums) {
        int min = nums[0], best = -1;
        for (int x : nums) {
            if (x > min) best = Math.max(best, x - min);
            else min = x;
        }
        return best;
    }
}
