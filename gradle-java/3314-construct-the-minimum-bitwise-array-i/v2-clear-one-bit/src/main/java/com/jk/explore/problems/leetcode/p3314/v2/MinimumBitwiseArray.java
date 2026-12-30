package com.jk.explore.problems.leetcode.p3314.v2;

import java.util.List;

public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] out = new int[nums.size()];
        for (int i = 0; i < out.length; i++) {
            int p = nums.get(i), low = ~p & p + 1;
            out[i] = p == 2 ? -1 : p - low / 2;
        }
        return out;
    }
}
