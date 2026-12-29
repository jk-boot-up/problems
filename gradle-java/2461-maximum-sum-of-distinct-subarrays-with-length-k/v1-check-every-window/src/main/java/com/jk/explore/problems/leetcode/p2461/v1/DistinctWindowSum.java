package com.jk.explore.problems.leetcode.p2461.v1;

import java.util.*;

public class DistinctWindowSum {

    public long maximumSubarraySum(int[] nums, int k) {
        long best = 0;
        for (int from = 0; from + k <= nums.length; from++) {
            MyHashSet<Integer> seen = new MyHashSet<>();
            long sum = 0;
            for (int i = from; i < from + k; i++) {
                seen.add(nums[i]);
                sum += nums[i];
            }
            if (seen.size() == k) best = Math.max(best, sum);
        }
        return best;
    }
}
