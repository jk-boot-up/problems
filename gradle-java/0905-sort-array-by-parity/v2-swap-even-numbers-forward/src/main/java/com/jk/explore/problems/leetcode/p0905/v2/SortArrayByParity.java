package com.jk.explore.problems.leetcode.p0905.v2;

import java.util.*;

public class SortArrayByParity {

    public int[] sortArrayByParity(int[] nums) {
        int even = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] % 2 != 0) continue;
            int t = nums[i];
            nums[i] = nums[even];
            nums[even++] = t;
        }
        return nums;
    }
}
