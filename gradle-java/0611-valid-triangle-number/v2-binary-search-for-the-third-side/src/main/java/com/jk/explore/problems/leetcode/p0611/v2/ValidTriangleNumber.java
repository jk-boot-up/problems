package com.jk.explore.problems.leetcode.p0611.v2;

import java.util.Arrays;

public class ValidTriangleNumber {

    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                int lo = j + 1, hi = nums.length;
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (nums[mid] < nums[i] + nums[j]) lo = mid + 1;
                    else hi = mid;
                }
                total += lo - j - 1;
            }
        }
        return total;
    }
}
