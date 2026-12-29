package com.jk.explore.problems.leetcode.p2048.v1;

import java.util.*;

public class BalancedNumber {

    public int nextBeautifulNumber(int n) {
        int x = n + 1;
        while (!isBalanced(x)) x++;
        return x;
    }

    private boolean isBalanced(int x) {
        int[] count = new int[10];
        for (int rest = x; rest > 0; rest /= 10) count[rest % 10]++;
        if (count[0] > 0) return false;
        for (int d = 1; d < 10; d++) if (count[d] > 0 && count[d] != d) return false;
        return true;
    }
}
