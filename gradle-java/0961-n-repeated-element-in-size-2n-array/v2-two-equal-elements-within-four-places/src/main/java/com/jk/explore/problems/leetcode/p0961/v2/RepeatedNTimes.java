package com.jk.explore.problems.leetcode.p0961.v2;

import java.util.*;

public class RepeatedNTimes {

    public int repeatedNTimes(int[] nums) {
        for (int i = 1; ; i++)
            for (int j = Math.max(0, i - 3); j < i; j++) if (nums[i] == nums[j]) return nums[i];
    }
}
