package com.jk.explore.problems.leetcode.p0016.v1;

import java.util.*;

public class ThreeSumClosest {

    public int threeSumClosest(int[] nums, int target) {
        int n = nums.length, best = nums[0] + nums[1] + nums[2];
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    int sum = nums[i] + nums[j] + nums[k];
                    if (Math.abs(sum - target) < Math.abs(best - target)) best = sum;
                }
            }
        }
        return best;
    }
}
