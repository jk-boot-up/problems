package com.jk.explore.problems.leetcode.p3318.v1;

import java.util.*;

public class WindowXSum {

    public int[] findXSum(int[] nums, int k, int x) {
        int[] out = new int[nums.length - k + 1];
        for (int start = 0; start < out.length; start++) {
            int[] count = new int[51];
            for (int i = start; i < start + k; i++) count[nums[i]]++;
            for (int taken = 0; taken < x; taken++) {
                int best = 0;
                for (int v = 1; v <= 50; v++) if (count[v] >= count[best]) best = v;
                out[start] += count[best] * best;
                count[best] = 0;
            }
        }
        return out;
    }
}
