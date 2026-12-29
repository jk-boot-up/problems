package com.jk.explore.problems.leetcode.p1920.v1;

import java.util.*;

public class ArrayFromPermutation {

    public int[] buildArray(int[] nums) {
        int[] ans = new int[nums.length];
        for (int i = 0; i < nums.length; i++) ans[i] = nums[nums[i]];
        return ans;
    }
}
