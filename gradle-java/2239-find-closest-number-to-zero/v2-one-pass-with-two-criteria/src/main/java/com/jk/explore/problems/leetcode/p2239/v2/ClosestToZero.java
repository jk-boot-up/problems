package com.jk.explore.problems.leetcode.p2239.v2;

import java.util.*;

public class ClosestToZero {

    public int findClosestNumber(int[] nums) {
        int best = nums[0];
        for (int x : nums) {
            int a = Math.abs(x), b = Math.abs(best);
            if (a < b || a == b && x > best) best = x;
        }
        return best;
    }
}
