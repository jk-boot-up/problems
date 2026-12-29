package com.jk.explore.problems.leetcode.p1814.v1;

import java.util.*;

public class NicePairs {

    public int countNicePairs(int[] nums) {
        int n = nums.length;
        int[] reversed = new int[n];
        for (int i = 0; i < n; i++)
            for (int rest = nums[i]; rest > 0; rest /= 10) reversed[i] = 10 * reversed[i] + rest % 10;
        long pairs = 0;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++) if (nums[i] + reversed[j] == nums[j] + reversed[i]) pairs++;
        return (int) (pairs % 1_000_000_007);
    }
}
