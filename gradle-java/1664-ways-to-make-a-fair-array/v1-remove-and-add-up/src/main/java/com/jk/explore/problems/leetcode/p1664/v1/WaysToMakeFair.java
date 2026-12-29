package com.jk.explore.problems.leetcode.p1664.v1;

import java.util.*;

public class WaysToMakeFair {

    public int waysToMakeFair(int[] nums) {
        int ways = 0;
        for (int skip = 0; skip < nums.length; skip++) {
            int difference = 0;
            for (int i = 0; i < nums.length; i++) {
                if (i == skip) continue;
                int at = i < skip ? i : i - 1;
                difference += at % 2 == 0 ? nums[i] : -nums[i];
            }
            if (difference == 0) ways++;
        }
        return ways;
    }
}
