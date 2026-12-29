package com.jk.explore.problems.leetcode.p2958.v2;

import java.util.*;

public class AtMostKFrequency {

    public int maxSubarrayLength(int[] nums, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int best = 0;
        for (int left = 0, right = 0; right < nums.length; right++) {
            count.merge(nums[right], 1, Integer::sum);
            while (count.get(nums[right]) > k) count.merge(nums[left++], -1, Integer::sum);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
