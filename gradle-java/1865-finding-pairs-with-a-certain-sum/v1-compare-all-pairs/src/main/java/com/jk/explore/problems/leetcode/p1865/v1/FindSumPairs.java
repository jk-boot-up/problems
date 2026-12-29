package com.jk.explore.problems.leetcode.p1865.v1;

import java.util.*;

public class FindSumPairs {

    private final int[] nums1, nums2;

    public FindSumPairs(int[] nums1, int[] nums2) {
        this.nums1 = nums1;
        this.nums2 = nums2;
    }

    public void add(int index, int val) {
        nums2[index] += val;
    }

    public int count(int tot) {
        int pairs = 0;
        for (int x : nums1) for (int y : nums2) if (x + y == tot) pairs++;
        return pairs;
    }
}
