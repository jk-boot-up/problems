package com.jk.explore.problems.leetcode.p0503.v1;

import java.util.*;

public class NextGreaterElementII {

    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            out[i] = -1;
            for (int step = 1; step < n; step++) {
                int next = nums[(i + step) % n];
                if (next > nums[i]) {
                    out[i] = next;
                    break;
                }
            }
        }
        return out;
    }
}
