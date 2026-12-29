package com.jk.explore.problems.leetcode.p1679.v1;

import java.util.*;

public class MaxKSumPairs {

    public int maxOperations(int[] nums, int k) {
        boolean[] used = new boolean[nums.length];
        int pairs = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length && !used[i]; j++) {
                if (used[j] || nums[i] + nums[j] != k) continue;
                used[i] = used[j] = true;
                pairs++;
            }
        }
        return pairs;
    }
}
