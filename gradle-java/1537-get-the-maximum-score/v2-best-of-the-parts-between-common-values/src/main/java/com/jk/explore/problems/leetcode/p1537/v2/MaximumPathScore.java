package com.jk.explore.problems.leetcode.p1537.v2;

import java.util.*;

public class MaximumPathScore {

    public int maxSum(int[] nums1, int[] nums2) {
        long a = 0, b = 0;
        int i = 0, j = 0;
        while (i < nums1.length || j < nums2.length) {
            if (j == nums2.length || i < nums1.length && nums1[i] < nums2[j]) a += nums1[i++];
            else if (i == nums1.length || nums2[j] < nums1[i]) b += nums2[j++];
            else {
                a = b = Math.max(a, b) + nums1[i++];
                j++;
            }
        }
        return (int) (Math.max(a, b) % 1_000_000_007);
    }
}
