package com.jk.explore.problems.leetcode.p3471.v2;

import java.util.*;

public class AlmostMissing {

    public int largestInteger(int[] nums, int k) {
        int n = nums.length, best = -1;
        int[] count = new int[51];
        for (int x : nums) count[x]++;
        for (int i = 0; i < n; i++) {
            boolean possible = k == n || count[nums[i]] == 1 && (k == 1 || i == 0 || i == n - 1);
            if (possible) best = Math.max(best, nums[i]);
        }
        return best;
    }
}
