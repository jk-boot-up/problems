package com.jk.explore.problems.leetcode.p0862.v1;

import java.util.*;

public class ShortestSubarrayAtLeastK {

    public int shortestSubarray(int[] nums, int k) {
        int best = nums.length + 1;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum < k) continue;
                best = Math.min(best, j - i + 1);
                break;
            }
        }
        return best > nums.length ? -1 : best;
    }
}
