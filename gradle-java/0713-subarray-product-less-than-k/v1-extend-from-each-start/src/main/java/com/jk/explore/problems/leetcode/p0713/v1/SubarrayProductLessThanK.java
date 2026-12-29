package com.jk.explore.problems.leetcode.p0713.v1;

import java.util.*;

public class SubarrayProductLessThanK {

    public int numSubarrayProductLessThanK(int[] nums, int k) {
        int count = 0;
        for (int start = 0; start < nums.length; start++) {
            long product = 1;
            for (int end = start; end < nums.length; end++) {
                product *= nums[end];
                if (product >= k) break;
                count++;
            }
        }
        return count;
    }
}
