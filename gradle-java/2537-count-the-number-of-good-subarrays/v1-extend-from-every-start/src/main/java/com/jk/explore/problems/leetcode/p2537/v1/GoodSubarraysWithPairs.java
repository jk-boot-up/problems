package com.jk.explore.problems.leetcode.p2537.v1;

import java.util.*;

public class GoodSubarraysWithPairs {

    public long countGood(int[] nums, int k) {
        long good = 0;
        for (int i = 0; i < nums.length; i++) {
            MyHashMap<Integer, Integer> count = new MyHashMap<>();
            long pairs = 0;
            for (int j = i; j < nums.length; j++) {
                pairs += count.merge(nums[j], 1, Integer::sum) - 1;
                if (pairs < k) continue;
                good += nums.length - j;
                break;
            }
        }
        return good;
    }
}
