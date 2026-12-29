package com.jk.explore.problems.leetcode.p0441.v2;

import java.util.*;

public class ArrangingCoins {

    public int arrangeCoins(int n) {
        long lo = 1, hi = n;
        while (lo < hi) {
            long mid = (lo + hi + 1) / 2;
            if (mid * (mid + 1) / 2 <= n) lo = mid;
            else hi = mid - 1;
        }
        return (int) lo;
    }
}
