package com.jk.explore.problems.leetcode.p3315.v1;

import java.util.List;

public class MinimumBitwiseArray {

    public int[] minBitwiseArray(List<Integer> nums) {
        int[] ans = new int[nums.size()];
        for (int i = 0; i < ans.length; i++) {
            int x = nums.get(i);
            ans[i] = -1;
            for (int bit = 1 << 29; bit > 0 && ans[i] < 0; bit >>= 1) {
                int a = x - bit;
                if ((x & bit) != 0 && (a | a + 1) == x) ans[i] = a;
            }
        }
        return ans;
    }
}
