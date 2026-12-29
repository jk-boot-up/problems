package com.jk.explore.problems.leetcode.p0724.v1;

import java.util.*;

public class FindPivotIndex {

    public int pivotIndex(int[] nums) {
        for (int i = 0; i < nums.length; i++) {
            int left = 0, right = 0;
            for (int j = 0; j < i; j++) left += nums[j];
            for (int j = i + 1; j < nums.length; j++) right += nums[j];
            if (left == right) return i;
        }
        return -1;
    }
}
