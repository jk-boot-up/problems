package com.jk.explore.problems.leetcode.p0801.v2;

import java.util.*;

public class SwapsForIncreasing {

    public int minSwap(int[] nums1, int[] nums2) {
        int keep = 0, swap = 1, n = nums1.length;
        for (int i = 1; i < n; i++) {
            int nextKeep = n, nextSwap = n;
            if (nums1[i] > nums1[i - 1] && nums2[i] > nums2[i - 1]) {
                nextKeep = keep;
                nextSwap = swap + 1;
            }
            if (nums1[i] > nums2[i - 1] && nums2[i] > nums1[i - 1]) {
                nextKeep = Math.min(nextKeep, swap);
                nextSwap = Math.min(nextSwap, keep + 1);
            }
            keep = nextKeep;
            swap = nextSwap;
        }
        return Math.min(keep, swap);
    }
}
