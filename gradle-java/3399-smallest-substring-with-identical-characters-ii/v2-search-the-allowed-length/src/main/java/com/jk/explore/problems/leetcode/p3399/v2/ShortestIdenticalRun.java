package com.jk.explore.problems.leetcode.p3399.v2;

import java.util.*;

public class ShortestIdenticalRun {

    public int minLength(String s, int numOps) {
        int n = s.length(), odd = 0;
        for (int i = 0; i < n; i++) if ((s.charAt(i) - '0') != i % 2) odd++;
        if (Math.min(odd, n - odd) <= numOps) return 1;
        int lo = 2, hi = n;
        while (lo < hi) {
            int length = (lo + hi) / 2;
            if (flips(s, length) <= numOps) hi = length;
            else lo = length + 1;
        }
        return lo;
    }

    private int flips(String s, int length) {
        int flips = 0;
        for (int i = 0, from = 0; i <= s.length(); i++) {
            if (i < s.length() && s.charAt(i) == s.charAt(from)) continue;
            flips += (i - from) / (length + 1);
            from = i;
        }
        return flips;
    }
}
