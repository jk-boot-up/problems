package com.jk.explore.problems.leetcode.p0945.v1;

import java.util.Arrays;

public class IncrementToUnique {

    public int minIncrementForUnique(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int moves = 0, next = 0;
        for (int x : sorted) {
            next = Math.max(next, x);
            moves += next - x;
            next++;
        }
        return moves;
    }
}
