package com.jk.explore.problems.leetcode.p2958.v1;

import java.util.*;

public class AtMostKFrequency {

    public int maxSubarrayLength(int[] nums, int k) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            MyHashMap<Integer, Integer> count = new MyHashMap<>();
            int j = i;
            while (j < nums.length && count.merge(nums[j], 1, Integer::sum) <= k) j++;
            best = Math.max(best, j - i);
        }
        return best;
    }
}
