package com.jk.explore.problems.leetcode.p0453.v1;

import java.util.*;

public class MinMovesEqual {

    public int minMoves(int[] nums) {
        for (int moves = 0; ; moves++) {
            int max = 0;
            boolean equal = true;
            for (int i = 1; i < nums.length; i++) {
                equal &= nums[i] == nums[0];
                if (nums[i] > nums[max]) max = i;
            }
            if (equal) return moves;
            for (int i = 0; i < nums.length; i++) if (i != max) nums[i]++;
        }
    }
}
