package com.jk.explore.problems.leetcode.p1752.v2;

import java.util.*;

public class SortedAndRotated {

    public boolean check(int[] nums) {
        int drops = 0;
        for (int i = 0; i < nums.length; i++) if (nums[i] > nums[(i + 1) % nums.length]) drops++;
        return drops <= 1;
    }
}
