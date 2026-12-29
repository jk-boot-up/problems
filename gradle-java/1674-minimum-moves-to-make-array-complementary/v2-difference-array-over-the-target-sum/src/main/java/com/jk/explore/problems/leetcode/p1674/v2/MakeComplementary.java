package com.jk.explore.problems.leetcode.p1674.v2;

import java.util.*;

public class MakeComplementary {

    public int minMoves(int[] nums, int limit) {
        int n = nums.length;
        int[] change = new int[2 * limit + 2];
        for (int i = 0; i < n / 2; i++) {
            int a = Math.min(nums[i], nums[n - 1 - i]), b = Math.max(nums[i], nums[n - 1 - i]);
            change[a + 1]--;         // from 2 moves to 1
            change[a + b]--;         // to 0
            change[a + b + 1]++;     // back to 1
            change[b + limit + 1]++; // back to 2
        }
        int moves = n, best = n;
        for (int target = 2; target <= 2 * limit; target++) {
            moves += change[target];
            best = Math.min(best, moves);
        }
        return best;
    }
}
