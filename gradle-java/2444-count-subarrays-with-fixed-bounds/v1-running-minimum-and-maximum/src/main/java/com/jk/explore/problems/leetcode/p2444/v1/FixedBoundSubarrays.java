package com.jk.explore.problems.leetcode.p2444.v1;

import java.util.*;

public class FixedBoundSubarrays {

    public long countSubarrays(int[] nums, int minK, int maxK) {
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            int min = nums[i], max = nums[i];
            for (int j = i; j < nums.length; j++) {
                min = Math.min(min, nums[j]);
                max = Math.max(max, nums[j]);
                if (min < minK || max > maxK) break;
                if (min == minK && max == maxK) total++;
            }
        }
        return total;
    }
}
