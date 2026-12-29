package com.jk.explore.problems.leetcode.p0674.v1;

import java.util.*;

public class LongestContinuousIncreasing {

    public int findLengthOfLCIS(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int end = start + 1;
            while (end < nums.length && nums[end] > nums[end - 1]) end++;
            best = Math.max(best, end - start);
        }
        return best;
    }
}
