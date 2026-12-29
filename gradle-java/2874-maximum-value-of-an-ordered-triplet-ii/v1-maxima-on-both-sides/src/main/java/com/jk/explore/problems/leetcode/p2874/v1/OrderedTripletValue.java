package com.jk.explore.problems.leetcode.p2874.v1;

import java.util.*;

public class OrderedTripletValue {

    public long maximumTripletValue(int[] nums) {
        int n = nums.length;
        int[] after = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) after[i] = Math.max(after[i + 1], nums[i]);
        long best = 0;
        int before = nums[0];
        for (int j = 1; j < n - 1; j++) {
            best = Math.max(best, (long) (before - nums[j]) * after[j + 1]);
            before = Math.max(before, nums[j]);
        }
        return best;
    }
}
