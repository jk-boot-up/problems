package com.jk.explore.problems.leetcode.p2563.v1;

import java.util.*;

public class CountFairPairs {

    public long countFairPairs(int[] nums, int lower, int upper) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = 0; j < i; j++) {
                int sum = nums[i] + nums[j];
                if (lower <= sum && sum <= upper) pairs++;
            }
        }
        return pairs;
    }
}
