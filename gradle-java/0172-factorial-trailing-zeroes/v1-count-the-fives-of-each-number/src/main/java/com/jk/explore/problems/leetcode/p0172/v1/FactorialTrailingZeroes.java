package com.jk.explore.problems.leetcode.p0172.v1;

import java.util.*;

public class FactorialTrailingZeroes {

    public int trailingZeroes(int n) {
        int fives = 0;
        for (int i = 5; i <= n; i += 5) for (int x = i; x % 5 == 0; x /= 5) fives++;
        return fives;
    }
}
