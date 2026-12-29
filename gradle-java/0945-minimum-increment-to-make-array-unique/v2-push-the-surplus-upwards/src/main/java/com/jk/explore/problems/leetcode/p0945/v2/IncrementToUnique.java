package com.jk.explore.problems.leetcode.p0945.v2;

import java.util.*;

public class IncrementToUnique {

    public int minIncrementForUnique(int[] nums) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1];
        for (int x : nums) count[x]++;
        int carried = 0, moves = 0;
        for (int c : count) {
            carried = Math.max(0, carried + c - 1);
            moves += carried;
        }
        return moves + carried * (carried - 1) / 2;
    }
}
