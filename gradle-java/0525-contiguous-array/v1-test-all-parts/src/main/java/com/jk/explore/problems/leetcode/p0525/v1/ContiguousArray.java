package com.jk.explore.problems.leetcode.p0525.v1;

import java.util.*;

public class ContiguousArray {

    public int findMaxLength(int[] nums) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int balance = 0;
            for (int end = start; end < nums.length; end++) {
                balance += nums[end] == 1 ? 1 : -1;
                if (balance == 0) best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }
}
