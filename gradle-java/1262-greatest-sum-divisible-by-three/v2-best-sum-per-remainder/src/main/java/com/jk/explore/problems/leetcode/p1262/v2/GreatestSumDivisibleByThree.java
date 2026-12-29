package com.jk.explore.problems.leetcode.p1262.v2;

import java.util.*;

public class GreatestSumDivisibleByThree {

    public int maxSumDivThree(int[] nums) {
        int none = -1_000_000_000;
        int[] best = {0, none, none};
        for (int x : nums) {
            int[] next = best.clone();
            for (int r = 0; r < 3; r++) next[(r + x) % 3] = Math.max(next[(r + x) % 3], best[r] + x);
            best = next;
        }
        return best[0];
    }
}
