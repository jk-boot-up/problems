package com.jk.explore.problems.leetcode.p1674.v1;

import java.util.*;

public class MakeComplementary {

    public int minMoves(int[] nums, int limit) {
        int n = nums.length, best = n;
        for (int target = 2; target <= 2 * limit; target++) {
            int moves = 0;
            for (int i = 0; i < n / 2; i++) {
                int a = nums[i], b = nums[n - 1 - i];
                if (a + b == target) continue;
                boolean one = target > Math.min(a, b) && target <= Math.max(a, b) + limit;
                moves += one ? 1 : 2;
            }
            best = Math.min(best, moves);
        }
        return best;
    }
}
