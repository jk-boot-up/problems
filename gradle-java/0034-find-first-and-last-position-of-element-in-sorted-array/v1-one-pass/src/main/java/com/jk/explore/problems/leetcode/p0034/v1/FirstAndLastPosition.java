package com.jk.explore.problems.leetcode.p0034.v1;

import java.util.*;

public class FirstAndLastPosition {

    public int[] searchRange(int[] nums, int target) {
        int[] range = {-1, -1};
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != target) continue;
            if (range[0] < 0) range[0] = i;
            range[1] = i;
        }
        return range;
    }
}
