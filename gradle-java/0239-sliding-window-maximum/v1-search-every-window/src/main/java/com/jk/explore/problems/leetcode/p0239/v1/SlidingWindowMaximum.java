package com.jk.explore.problems.leetcode.p0239.v1;

import java.util.*;

public class SlidingWindowMaximum {

    public int[] maxSlidingWindow(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        for (int start = 0; start < out.length; start++) {
            out[start] = nums[start];
            for (int i = start + 1; i < start + k; i++) out[start] = Math.max(out[start], nums[i]);
        }
        return out;
    }
}
