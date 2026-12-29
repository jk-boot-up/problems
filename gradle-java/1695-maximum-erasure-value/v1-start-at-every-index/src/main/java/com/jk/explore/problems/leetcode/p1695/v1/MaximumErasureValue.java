package com.jk.explore.problems.leetcode.p1695.v1;

import java.util.*;

public class MaximumErasureValue {

    public int maximumUniqueSubarray(int[] nums) {
        int best = 0;
        for (int from = 0; from < nums.length; from++) {
            MyHashSet<Integer> seen = new MyHashSet<>();
            int sum = 0;
            for (int i = from; i < nums.length && !seen.contains(nums[i]); i++) {
                seen.add(nums[i]);
                sum += nums[i];
            }
            best = Math.max(best, sum);
        }
        return best;
    }
}
