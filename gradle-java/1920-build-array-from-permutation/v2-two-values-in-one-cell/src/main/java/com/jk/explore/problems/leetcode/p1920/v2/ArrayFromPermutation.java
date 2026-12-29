package com.jk.explore.problems.leetcode.p1920.v2;

import java.util.*;

public class ArrayFromPermutation {

    public int[] buildArray(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) nums[i] += n * (nums[nums[i]] % n);
        for (int i = 0; i < n; i++) nums[i] /= n;
        return nums;
    }
}
