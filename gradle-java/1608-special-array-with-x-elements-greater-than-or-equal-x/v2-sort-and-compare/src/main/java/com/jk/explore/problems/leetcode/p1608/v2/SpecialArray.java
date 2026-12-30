package com.jk.explore.problems.leetcode.p1608.v2;

import java.util.Arrays;

public class SpecialArray {

    public int specialArray(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        for (int i = 0; i < sorted.length; i++) {
            int x = sorted.length - i;
            if (sorted[i] >= x && (i == 0 || sorted[i - 1] < x)) return x;
        }
        return -1;
    }
}
