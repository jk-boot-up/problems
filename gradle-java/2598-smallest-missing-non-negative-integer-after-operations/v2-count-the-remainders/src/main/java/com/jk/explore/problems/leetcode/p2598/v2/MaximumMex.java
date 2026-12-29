package com.jk.explore.problems.leetcode.p2598.v2;

import java.util.*;

public class MaximumMex {

    public int findSmallestInteger(int[] nums, int value) {
        int[] supply = new int[value];
        for (int x : nums) supply[Math.floorMod(x, value)]++;
        int mex = 0;
        while (supply[mex % value]-- > 0) mex++;
        return mex;
    }
}
