package com.jk.explore.problems.leetcode.p2529.v1;

import java.util.*;

public class PositiveNegativeCount {

    public int maximumCount(int[] nums) {
        int positive = 0, negative = 0;
        for (int x : nums) {
            if (x > 0) positive++;
            if (x < 0) negative++;
        }
        return Math.max(positive, negative);
    }
}
