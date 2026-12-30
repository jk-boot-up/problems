package com.jk.explore.problems.leetcode.p2974.v2;

import java.util.Arrays;

public class NumberGame {

    public int[] numberGame(int[] nums) {
        int[] arr = nums.clone();
        Arrays.sort(arr);
        for (int i = 0; i < arr.length; i += 2) {
            int alice = arr[i];
            arr[i] = arr[i + 1];
            arr[i + 1] = alice;
        }
        return arr;
    }
}
