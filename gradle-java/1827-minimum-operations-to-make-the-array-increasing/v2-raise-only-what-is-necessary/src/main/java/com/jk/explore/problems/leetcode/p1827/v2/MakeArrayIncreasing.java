package com.jk.explore.problems.leetcode.p1827.v2;

import java.util.*;

public class MakeArrayIncreasing {

    public int minOperations(int[] nums) {
        int operations = 0, last = 0;
        for (int x : nums) {
            last = Math.max(x, last + 1);
            operations += last - x;
        }
        return operations;
    }
}
