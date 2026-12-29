package com.jk.explore.problems.leetcode.p0718.v1;

import java.util.*;

public class LongestRepeatedSubarray {

    public int findLength(int[] nums1, int[] nums2) {
        int[] length = new int[nums2.length + 1]; // length[j + 1] belongs to nums2[j]
        int best = 0;
        for (int x : nums1) {
            for (int j = nums2.length - 1; j >= 0; j--) {
                length[j + 1] = x == nums2[j] ? length[j] + 1 : 0;
                best = Math.max(best, length[j + 1]);
            }
        }
        return best;
    }
}
