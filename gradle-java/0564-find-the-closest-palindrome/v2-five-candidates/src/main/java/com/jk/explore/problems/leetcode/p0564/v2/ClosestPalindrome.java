package com.jk.explore.problems.leetcode.p0564.v2;

import java.util.*;

public class ClosestPalindrome {

    public String nearestPalindromic(String n) {
        int d = n.length();
        long number = Long.parseLong(n), prefix = Long.parseLong(n.substring(0, (d + 1) / 2));
        long[] candidates = {power(d - 1) - 1, power(d) + 1, mirror(prefix - 1, d), mirror(prefix, d), mirror(prefix + 1, d)};
        long best = -1;
        for (long c : candidates) {
            if (c == number || c < 0) continue;
            long now = Math.abs(c - number), before = Math.abs(best - number);
            if (best < 0 || now < before || now == before && c < best) best = c;
        }
        return String.valueOf(best);
    }

    private long mirror(long prefix, int digits) {
        long result = prefix;
        for (long rest = digits % 2 == 0 ? prefix : prefix / 10; rest > 0; rest /= 10) result = 10 * result + rest % 10;
        return result;
    }

    private long power(int exponent) {
        long p = 1;
        while (exponent-- > 0) p *= 10;
        return p;
    }
}
