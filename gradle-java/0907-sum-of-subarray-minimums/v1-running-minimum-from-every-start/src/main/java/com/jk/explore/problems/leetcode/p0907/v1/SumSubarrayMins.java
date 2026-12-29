package com.jk.explore.problems.leetcode.p0907.v1;

import java.util.*;

public class SumSubarrayMins {

    public int sumSubarrayMins(int[] arr) {
        long sum = 0;
        for (int i = 0; i < arr.length; i++) {
            int min = arr[i];
            for (int j = i; j < arr.length; j++) {
                min = Math.min(min, arr[j]);
                sum += min;
            }
        }
        return (int) (sum % 1_000_000_007);
    }
}
