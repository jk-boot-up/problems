package com.jk.explore.problems.leetcode.p2929.v2;

import java.util.*;

public class DistributeCandies {

    public long distributeCandies(int n, int limit) {
        int over = limit + 1;
        return ways(n) - 3 * ways(n - over) + 3 * ways(n - 2L * over) - ways(n - 3L * over);
    }

    private long ways(long candies) {
        return candies < 0 ? 0 : (candies + 2) * (candies + 1) / 2;
    }
}
