package com.jk.explore.problems.leetcode.p2444.v2;

import java.util.*;

public class FixedBoundSubarrays {

    public long countSubarrays(int[] nums, int minK, int maxK) {
        long total = 0;
        int lastMin = -1, lastMax = -1, lastBad = -1;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == minK) lastMin = i;
            if (nums[i] == maxK) lastMax = i;
            if (nums[i] < minK || nums[i] > maxK) lastBad = i;
            total += Math.max(0, Math.min(lastMin, lastMax) - lastBad);
        }
        return total;
    }
}
