package com.jk.explore.problems.leetcode.p1749.v1;

import java.util.*;

public class MaximumAbsoluteSum {

    public int maxAbsoluteSum(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                best = Math.max(best, Math.abs(sum));
            }
        }
        return best;
    }
}
