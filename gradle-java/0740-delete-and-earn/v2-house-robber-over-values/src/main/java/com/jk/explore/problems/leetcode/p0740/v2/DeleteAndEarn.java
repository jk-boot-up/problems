package com.jk.explore.problems.leetcode.p0740.v2;

import java.util.*;

public class DeleteAndEarn {

    public int deleteAndEarn(int[] nums) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] points = new int[max + 1];
        for (int x : nums) points[x] += x;
        int skip = 0, best = 0; // best without the previous value, best overall
        for (int p : points) {
            int take = skip + p;
            skip = best;
            best = Math.max(best, take);
        }
        return best;
    }
}
