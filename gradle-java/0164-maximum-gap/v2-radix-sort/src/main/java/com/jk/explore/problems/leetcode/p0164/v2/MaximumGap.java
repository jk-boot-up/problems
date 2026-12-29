package com.jk.explore.problems.leetcode.p0164.v2;

import java.util.*;

public class MaximumGap {

    public int maximumGap(int[] nums) {
        int[] a = nums.clone();
        for (int shift = 0; shift < 32; shift += 16) {
            int[] start = new int[(1 << 16) + 1], out = new int[a.length];
            for (int x : a) start[(x >> shift & 0xFFFF) + 1]++;
            for (int i = 1; i < start.length; i++) start[i] += start[i - 1];
            for (int x : a) out[start[x >> shift & 0xFFFF]++] = x;
            a = out;
        }
        int gap = 0;
        for (int i = 1; i < a.length; i++) gap = Math.max(gap, a[i] - a[i - 1]);
        return gap;
    }
}
