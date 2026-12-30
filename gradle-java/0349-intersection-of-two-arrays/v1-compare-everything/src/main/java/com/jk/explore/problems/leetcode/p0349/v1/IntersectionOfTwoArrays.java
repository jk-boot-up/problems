package com.jk.explore.problems.leetcode.p0349.v1;

import java.util.Arrays;

public class IntersectionOfTwoArrays {

    public int[] intersection(int[] nums1, int[] nums2) {
        int[] out = new int[Math.min(nums1.length, nums2.length)];
        int size = 0;
        for (int x : nums1) if (!contains(out, size, x) && contains(nums2, nums2.length, x)) out[size++] = x;
        return Arrays.copyOf(out, size);
    }

    private boolean contains(int[] a, int length, int x) {
        for (int i = 0; i < length; i++) if (a[i] == x) return true;
        return false;
    }
}
