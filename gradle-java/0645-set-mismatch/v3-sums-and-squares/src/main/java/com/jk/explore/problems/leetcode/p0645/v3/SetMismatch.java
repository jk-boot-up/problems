package com.jk.explore.problems.leetcode.p0645.v3;

import java.util.*;

public class SetMismatch {

    public int[] findErrorNums(int[] nums) {
        long difference = 0, squares = 0;
        for (int i = 0; i < nums.length; i++) {
            long expected = i + 1, x = nums[i];
            difference += x - expected;
            squares += x * x - expected * expected;
        }
        long sum = squares / difference;
        int duplicate = (int) ((sum + difference) / 2);
        return new int[]{duplicate, (int) (sum - duplicate)};
    }
}
