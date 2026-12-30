package com.jk.explore.problems.leetcode.p0350.v1;

import java.util.Arrays;

public class IntersectionOfTwoArraysII {

    public int[] intersect(int[] nums1, int[] nums2) {
        boolean[] used = new boolean[nums2.length];
        int[] out = new int[Math.min(nums1.length, nums2.length)];
        int size = 0;
        for (int x : nums1) {
            for (int j = 0; j < nums2.length; j++) {
                if (used[j] || nums2[j] != x) continue;
                used[j] = true;
                out[size++] = x;
                break;
            }
        }
        return Arrays.copyOf(out, size);
    }
}
