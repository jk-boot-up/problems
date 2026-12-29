package com.jk.explore.problems.leetcode.p1865.v2;

import java.util.*;

public class FindSumPairs {

    private final int[] nums1, nums2;
    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();

    public FindSumPairs(int[] nums1, int[] nums2) {
        this.nums1 = nums1;
        this.nums2 = nums2;
        for (int x : nums2) count.merge(x, 1, Integer::sum);
    }

    public void add(int index, int val) {
        count.merge(nums2[index], -1, Integer::sum);
        nums2[index] += val;
        count.merge(nums2[index], 1, Integer::sum);
    }

    public int count(int tot) {
        int pairs = 0;
        for (int x : nums1) pairs += count.getOrDefault(tot - x, 0);
        return pairs;
    }
}
