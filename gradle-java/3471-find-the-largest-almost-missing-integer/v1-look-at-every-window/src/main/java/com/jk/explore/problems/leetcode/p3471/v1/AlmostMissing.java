package com.jk.explore.problems.leetcode.p3471.v1;

import java.util.*;

public class AlmostMissing {

    public int largestInteger(int[] nums, int k) {
        int[] windows = new int[51], last = new int[51];
        for (int start = 0; start + k <= nums.length; start++) {
            for (int i = start; i < start + k; i++) {
                if (last[nums[i]] == start + 1) continue; // already counted in this window
                last[nums[i]] = start + 1;
                windows[nums[i]]++;
            }
        }
        int best = 50;
        while (best >= 0 && windows[best] != 1) best--;
        return best;
    }
}
