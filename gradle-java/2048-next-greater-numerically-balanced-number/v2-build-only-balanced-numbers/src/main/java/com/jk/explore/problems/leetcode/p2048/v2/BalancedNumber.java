package com.jk.explore.problems.leetcode.p2048.v2;

import java.util.*;

public class BalancedNumber {

    private final int[] count = new int[10];
    private int limit;

    public int nextBeautifulNumber(int n) {
        limit = n;
        for (int length = String.valueOf(n).length(); ; length++) {
            int found = build(0, length);
            if (found > 0) return found;
        }
    }

    private int build(int number, int left) {
        int missing = 0;
        for (int d = 1; d < 10; d++) {
            if (count[d] > d) return 0;
            if (count[d] > 0) missing += d - count[d];
        }
        if (missing > left) return 0;
        if (left == 0) return number > limit ? number : 0;
        int found = 0;
        for (int d = 1; d < 10 && found == 0; d++) {
            count[d]++;
            found = build(10 * number + d, left - 1);
            count[d]--;
        }
        return found;
    }
}
