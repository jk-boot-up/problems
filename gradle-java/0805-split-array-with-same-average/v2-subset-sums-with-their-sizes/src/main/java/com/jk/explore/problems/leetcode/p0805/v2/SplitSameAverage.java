package com.jk.explore.problems.leetcode.p0805.v2;

import java.util.*;

public class SplitSameAverage {

    public boolean splitArraySameAverage(int[] nums) {
        int n = nums.length, total = 0;
        for (int x : nums) total += x;
        int[] sizes = new int[total + 1];
        sizes[0] = 1;
        for (int x : nums)
            for (int s = total; s >= x; s--) sizes[s] |= sizes[s - x] << 1;
        for (int k = 1; k < n; k++)
            if (total * k % n == 0 && (sizes[total * k / n] >> k & 1) == 1) return true;
        return false;
    }
}
