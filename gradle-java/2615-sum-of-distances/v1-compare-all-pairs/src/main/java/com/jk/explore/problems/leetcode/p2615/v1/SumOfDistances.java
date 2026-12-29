package com.jk.explore.problems.leetcode.p2615.v1;

import java.util.*;

public class SumOfDistances {

    public long[] distance(int[] nums) {
        long[] out = new long[nums.length];
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                if (nums[i] != nums[j]) continue;
                out[i] += j - i;
                out[j] += j - i;
            }
        }
        return out;
    }
}
