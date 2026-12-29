package com.jk.explore.problems.leetcode.p0704.v1;

import java.util.*;

public class BinarySearch {

    public int search(int[] nums, int target) {
        for (int i = 0; i < nums.length && nums[i] <= target; i++) if (nums[i] == target) return i;
        return -1;
    }
}
