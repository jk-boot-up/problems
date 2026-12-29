package com.jk.explore.problems.leetcode.p0413.v1;

import java.util.*;

public class ArithmeticSlices {

    public int numberOfArithmeticSlices(int[] nums) {
        int count = 0;
        for (int i = 0; i + 2 < nums.length; i++)
            for (int j = i + 2; j < nums.length && nums[j] - nums[j - 1] == nums[i + 1] - nums[i]; j++) count++;
        return count;
    }
}
