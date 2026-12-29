package com.jk.explore.problems.leetcode.p0565.v1;

import java.util.*;

public class ArrayNesting {

    public int arrayNesting(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int length = 1;
            for (int i = nums[start]; i != start; i = nums[i]) length++;
            best = Math.max(best, length);
        }
        return best;
    }
}
