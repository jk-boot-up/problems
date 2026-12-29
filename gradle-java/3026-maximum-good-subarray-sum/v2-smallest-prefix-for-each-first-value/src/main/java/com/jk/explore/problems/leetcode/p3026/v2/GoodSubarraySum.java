package com.jk.explore.problems.leetcode.p3026.v2;

import java.util.*;

public class GoodSubarraySum {

    public long maximumSubarraySum(int[] nums, int k) {
        MyHashMap<Integer, Long> before = new MyHashMap<>(); // first value -> smallest prefix sum in front of it
        long sum = 0, best = Long.MIN_VALUE;
        for (int x : nums) {
            before.merge(x, sum, Math::min);
            sum += x;
            for (int first : new int[]{x - k, x + k}) {
                Long prefix = before.get(first);
                if (prefix != null) best = Math.max(best, sum - prefix);
            }
        }
        return best == Long.MIN_VALUE ? 0 : best;
    }
}
