package com.jk.explore.problems.leetcode.p2461.v2;

import java.util.*;

public class DistinctWindowSum {

    public long maximumSubarraySum(int[] nums, int k) {
        MyHashMap<Integer, Integer> last = new MyHashMap<>();
        long sum = 0, best = 0;
        int from = 0;
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            int start = Math.max(from, Math.max(i - k + 1, last.getOrDefault(nums[i], -1) + 1));
            while (from < start) sum -= nums[from++];
            last.put(nums[i], i);
            if (i - from + 1 == k) best = Math.max(best, sum);
        }
        return best;
    }
}
