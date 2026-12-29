package com.jk.explore.problems.leetcode.p0279.v1;

import java.util.*;

public class PerfectSquares {

    public int numSquares(int n) {
        if (n == 0) return 0;
        int best = n;
        for (int s = 1; s * s <= n; s++) best = Math.min(best, 1 + numSquares(n - s * s));
        return best;
    }
}
