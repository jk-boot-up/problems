package com.jk.explore.problems.leetcode.p0152.v1;

import java.util.*;

public class MaximumProductSubarray {

    public int maxProduct(int[] nums) {
        int best = nums[0];
        for (int start = 0; start < nums.length; start++) {
            int product = 1;
            for (int end = start; end < nums.length; end++) {
                product *= nums[end];
                best = Math.max(best, product);
            }
        }
        return best;
    }
}
