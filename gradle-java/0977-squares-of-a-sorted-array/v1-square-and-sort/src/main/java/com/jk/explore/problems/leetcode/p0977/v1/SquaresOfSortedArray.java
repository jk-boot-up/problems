package com.jk.explore.problems.leetcode.p0977.v1;

import java.util.Arrays;

public class SquaresOfSortedArray {

    public int[] sortedSquares(int[] nums) {
        int[] squares = new int[nums.length];
        for (int i = 0; i < nums.length; i++) squares[i] = nums[i] * nums[i];
        Arrays.sort(squares);
        return squares;
    }
}
