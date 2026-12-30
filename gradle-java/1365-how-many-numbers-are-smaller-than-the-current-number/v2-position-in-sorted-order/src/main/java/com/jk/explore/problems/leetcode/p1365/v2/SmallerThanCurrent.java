package com.jk.explore.problems.leetcode.p1365.v2;

import java.util.Arrays;

public class SmallerThanCurrent {

    public int[] smallerNumbersThanCurrent(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        MyHashMap<Integer, Integer> first = new MyHashMap<>();
        for (int i = 0; i < sorted.length; i++) first.putIfAbsent(sorted[i], i);
        int[] out = new int[nums.length];
        for (int i = 0; i < nums.length; i++) out[i] = first.get(nums[i]);
        return out;
    }
}
