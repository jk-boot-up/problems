package com.jk.explore.problems.leetcode.p2441.v2;

import java.util.Arrays;

public class LargestWithNegative {

    public int findMaxK(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int left = 0, right = sorted.length - 1;
        while (left < right) {
            int sum = sorted[left] + sorted[right];
            if (sum == 0) return sorted[right];
            if (sum < 0) left++;
            else right--;
        }
        return -1;
    }
}
