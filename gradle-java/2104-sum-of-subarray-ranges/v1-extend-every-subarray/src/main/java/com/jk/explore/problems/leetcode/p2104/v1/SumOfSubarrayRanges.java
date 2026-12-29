package com.jk.explore.problems.leetcode.p2104.v1;

import java.util.*;

public class SumOfSubarrayRanges {

    public long subArrayRanges(int[] nums) {
        long sum = 0;
        for (int i = 0; i < nums.length; i++) {
            int min = nums[i], max = nums[i];
            for (int j = i + 1; j < nums.length; j++) {
                min = Math.min(min, nums[j]);
                max = Math.max(max, nums[j]);
                sum += (long) max - min;
            }
        }
        return sum;
    }
}
