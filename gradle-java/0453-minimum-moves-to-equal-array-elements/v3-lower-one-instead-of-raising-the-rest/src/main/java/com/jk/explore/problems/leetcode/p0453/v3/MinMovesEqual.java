package com.jk.explore.problems.leetcode.p0453.v3;

import java.util.*;

public class MinMovesEqual {

    public int minMoves(int[] nums) {
        long sum = 0;
        int min = Integer.MAX_VALUE;
        for (int x : nums) {
            sum += x;
            min = Math.min(min, x);
        }
        return (int) (sum - (long) min * nums.length);
    }
}
