package com.jk.explore.problems.leetcode.p0829.v1;

import java.util.*;

public class ConsecutiveNumbersSum {

    public int consecutiveNumbersSum(int n) {
        int ways = 0;
        for (int k = 1, rest = n; rest > 0; rest -= k++) if (rest % k == 0) ways++;
        return ways;
    }
}
