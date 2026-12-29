package com.jk.explore.problems.leetcode.p2419.v1;

import java.util.*;

public class LongestMaximumAnd {

    public int longestSubarray(int[] nums) {
        int max = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            int and = nums[i];
            for (int j = i; j < nums.length; j++) {
                and &= nums[j];
                if (and > max) {
                    max = and;
                    best = 0;
                }
                if (and == max) best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
