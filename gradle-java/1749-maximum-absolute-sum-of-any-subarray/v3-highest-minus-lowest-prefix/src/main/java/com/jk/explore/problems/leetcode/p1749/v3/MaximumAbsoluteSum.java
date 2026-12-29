package com.jk.explore.problems.leetcode.p1749.v3;

import java.util.*;

public class MaximumAbsoluteSum {

    public int maxAbsoluteSum(int[] nums) {
        int prefix = 0, min = 0, max = 0;
        for (int x : nums) {
            prefix += x;
            min = Math.min(min, prefix);
            max = Math.max(max, prefix);
        }
        return max - min;
    }
}
