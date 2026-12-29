package com.jk.explore.problems.leetcode.p1608.v3;

import java.util.*;

public class SpecialArray {

    public int specialArray(int[] nums) {
        int n = nums.length, atLeast = 0;
        int[] count = new int[n + 1];
        for (int v : nums) count[Math.min(v, n)]++;
        for (int x = n; x > 0; x--) {
            atLeast += count[x];
            if (atLeast == x) return x;
        }
        return -1;
    }
}
