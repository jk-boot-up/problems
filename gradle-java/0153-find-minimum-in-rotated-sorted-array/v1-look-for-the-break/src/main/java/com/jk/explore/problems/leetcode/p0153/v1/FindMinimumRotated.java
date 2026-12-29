package com.jk.explore.problems.leetcode.p0153.v1;

import java.util.*;

public class FindMinimumRotated {

    public int findMin(int[] nums) {
        for (int i = 1; i < nums.length; i++) if (nums[i] < nums[i - 1]) return nums[i];
        return nums[0];
    }
}
