package com.jk.explore.problems.leetcode.p1512.v1;

import java.util.*;

public class NumberOfGoodPairs {

    public int numIdenticalPairs(int[] nums) {
        int pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) if (nums[i] == nums[j]) pairs++;
        return pairs;
    }
}
