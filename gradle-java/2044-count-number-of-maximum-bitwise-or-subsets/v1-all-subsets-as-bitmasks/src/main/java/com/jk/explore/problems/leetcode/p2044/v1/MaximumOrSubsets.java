package com.jk.explore.problems.leetcode.p2044.v1;

import java.util.*;

public class MaximumOrSubsets {

    public int countMaxOrSubsets(int[] nums) {
        int all = 1 << nums.length, count = 0;
        int[] or = new int[all];
        for (int mask = 1; mask < all; mask++) or[mask] = or[mask & mask - 1] | nums[Integer.numberOfTrailingZeros(mask)];
        for (int x : or) if (x == or[all - 1]) count++;
        return count;
    }
}
