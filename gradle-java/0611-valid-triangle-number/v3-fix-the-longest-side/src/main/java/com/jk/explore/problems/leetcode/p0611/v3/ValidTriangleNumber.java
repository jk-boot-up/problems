package com.jk.explore.problems.leetcode.p0611.v3;

import java.util.Arrays;

public class ValidTriangleNumber {

    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int total = 0;
        for (int c = nums.length - 1; c >= 2; c--) {
            for (int lo = 0, hi = c - 1; lo < hi; ) {
                if (nums[lo] + nums[hi] > nums[c]) total += hi-- - lo;
                else lo++;
            }
        }
        return total;
    }
}
