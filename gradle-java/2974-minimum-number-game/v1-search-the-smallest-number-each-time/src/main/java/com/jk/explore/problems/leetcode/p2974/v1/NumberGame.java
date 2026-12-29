package com.jk.explore.problems.leetcode.p2974.v1;

import java.util.*;

public class NumberGame {

    public int[] numberGame(int[] nums) {
        int[] left = nums.clone(), arr = new int[nums.length];
        for (int i = 0; i < arr.length; i += 2) {
            int alice = removeSmallest(left), bob = removeSmallest(left);
            arr[i] = bob;
            arr[i + 1] = alice;
        }
        return arr;
    }

    private int removeSmallest(int[] left) {
        int best = 0;
        for (int i = 1; i < left.length; i++) if (left[i] < left[best]) best = i;
        int value = left[best];
        left[best] = Integer.MAX_VALUE;
        return value;
    }
}
