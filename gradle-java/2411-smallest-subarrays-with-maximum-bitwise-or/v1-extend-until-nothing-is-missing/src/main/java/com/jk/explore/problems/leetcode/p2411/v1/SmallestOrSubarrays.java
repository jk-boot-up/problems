package com.jk.explore.problems.leetcode.p2411.v1;

import java.util.*;

public class SmallestOrSubarrays {

    public int[] smallestSubarrays(int[] nums) {
        int n = nums.length;
        int[] suffix = new int[n + 1], out = new int[n];
        for (int i = n - 1; i >= 0; i--) suffix[i] = suffix[i + 1] | nums[i];
        for (int i = 0; i < n; i++) {
            int or = nums[i], end = i;
            while (or != suffix[i]) or |= nums[++end];
            out[i] = end - i + 1;
        }
        return out;
    }
}
