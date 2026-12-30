package com.jk.explore.problems.leetcode.p1929.v2;

import java.util.Arrays;

public class ConcatenationOfArray {

    public int[] getConcatenation(int[] nums) {
        int[] out = Arrays.copyOf(nums, 2 * nums.length);
        System.arraycopy(nums, 0, out, nums.length, nums.length);
        return out;
    }
}
