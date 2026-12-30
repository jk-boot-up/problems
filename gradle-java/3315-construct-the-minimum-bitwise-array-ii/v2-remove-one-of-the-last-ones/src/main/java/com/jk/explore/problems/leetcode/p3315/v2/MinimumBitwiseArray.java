package com.jk.explore.problems.leetcode.p3315.v2;

import java.util.List;

public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] ans = new int[nums.size()];
        for (int i = 0; i < ans.length; i++) {
            int x = nums.get(i), above = x + 1 & -(x + 1);
            ans[i] = x == 2 ? -1 : x - above / 2;
        }
        return ans;
    }
}
