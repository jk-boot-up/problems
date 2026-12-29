package com.jk.explore.problems.leetcode.p0283.v1;

import java.util.*;

public class MoveZeroes {

    public void moveZeroes(int[] nums) {
        int[] result = new int[nums.length];
        int k = 0;
        for (int x : nums) if (x != 0) result[k++] = x;
        System.arraycopy(result, 0, nums, 0, nums.length);
    }
}
