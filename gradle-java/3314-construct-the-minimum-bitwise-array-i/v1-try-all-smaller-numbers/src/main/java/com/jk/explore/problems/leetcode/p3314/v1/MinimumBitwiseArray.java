package com.jk.explore.problems.leetcode.p3314.v1;

import java.util.List;

public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] out = new int[nums.size()];
        for (int i = 0; i < out.length; i++) {
            int x = 1;
            while (x < nums.get(i) && (x | x + 1) != nums.get(i)) x++;
            out[i] = x < nums.get(i) ? x : -1;
        }
        return out;
    }
}
