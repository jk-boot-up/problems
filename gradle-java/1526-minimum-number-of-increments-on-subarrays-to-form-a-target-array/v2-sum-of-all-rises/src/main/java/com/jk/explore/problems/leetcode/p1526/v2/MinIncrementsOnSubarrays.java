package com.jk.explore.problems.leetcode.p1526.v2;

import java.util.*;

public class MinIncrementsOnSubarrays {

    public int minNumberOperations(int[] target) {
        int operations = target[0];
        for (int i = 1; i < target.length; i++) operations += Math.max(0, target[i] - target[i - 1]);
        return operations;
    }
}
