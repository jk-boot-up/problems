package com.jk.explore.problems.leetcode.p0164.v1;

import java.util.Arrays;

public class MaximumGap {

    public int maximumGap(int[] nums) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int gap = 0;
        for (int i = 1; i < a.length; i++) gap = Math.max(gap, a[i] - a[i - 1]);
        return gap;
    }
}
