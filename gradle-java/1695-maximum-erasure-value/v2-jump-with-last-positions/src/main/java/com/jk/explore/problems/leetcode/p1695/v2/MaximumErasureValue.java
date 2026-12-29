package com.jk.explore.problems.leetcode.p1695.v2;

import java.util.*;

public class MaximumErasureValue {

    public int maximumUniqueSubarray(int[] nums) {
        int[] prefix = new int[nums.length + 1], after = new int[10_001];
        int best = 0, from = 0;
        for (int i = 0; i < nums.length; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
            from = Math.max(from, after[nums[i]]);
            best = Math.max(best, prefix[i + 1] - prefix[from]);
            after[nums[i]] = i + 1;
        }
        return best;
    }
}
