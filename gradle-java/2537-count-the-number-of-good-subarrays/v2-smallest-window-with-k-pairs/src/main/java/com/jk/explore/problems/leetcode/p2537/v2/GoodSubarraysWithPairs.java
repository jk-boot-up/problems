package com.jk.explore.problems.leetcode.p2537.v2;

import java.util.*;

public class GoodSubarraysWithPairs {

    public long countGood(int[] nums, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        long pairs = 0, good = 0;
        int from = 0;
        for (int x : nums) {
            pairs += count.merge(x, 1, Integer::sum) - 1;
            while (pairs >= k) pairs -= count.merge(nums[from++], -1, Integer::sum);
            good += from;
        }
        return good;
    }
}
