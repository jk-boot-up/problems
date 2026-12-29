package com.jk.explore.problems.leetcode.p1863.v2;

import java.util.*;

public class SubsetXorTotals {

    public int subsetXORSum(int[] nums) {
        int bits = 0;
        for (int x : nums) bits |= x;
        return bits << nums.length - 1;
    }
}
