package com.jk.explore.problems.leetcode.p2929.v1;

import java.util.*;

public class DistributeCandies {

    public long distributeCandies(int n, int limit) {
        long total = 0;
        for (int first = 0; first <= Math.min(n, limit); first++) {
            int rest = n - first;
            total += Math.max(0, Math.min(rest, limit) - Math.max(0, rest - limit) + 1);
        }
        return total;
    }
}
