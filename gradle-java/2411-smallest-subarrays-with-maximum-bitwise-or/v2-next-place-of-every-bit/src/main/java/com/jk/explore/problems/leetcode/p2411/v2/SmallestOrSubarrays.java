package com.jk.explore.problems.leetcode.p2411.v2;

import java.util.*;

public class SmallestOrSubarrays {

    public int[] smallestSubarrays(int[] nums) {
        int n = nums.length;
        int[] next = new int[30], out = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int end = i;
            for (int b = 0; b < 30; b++) {
                if ((nums[i] >> b & 1) == 1) next[b] = i;
                end = Math.max(end, next[b]);
            }
            out[i] = end - i + 1;
        }
        return out;
    }
}
