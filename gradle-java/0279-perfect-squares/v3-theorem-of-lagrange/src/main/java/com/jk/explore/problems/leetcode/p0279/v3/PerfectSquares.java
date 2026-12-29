package com.jk.explore.problems.leetcode.p0279.v3;

import java.util.*;

public class PerfectSquares {

    public int numSquares(int n) {
        if (isSquare(n)) return 1;
        int rest = n;
        while (rest % 4 == 0) rest /= 4;
        if (rest % 8 == 7) return 4;
        for (int s = 1; s * s <= n; s++) if (isSquare(n - s * s)) return 2;
        return 3;
    }

    private boolean isSquare(int x) {
        int root = (int) Math.sqrt(x);
        return root * root == x;
    }
}
