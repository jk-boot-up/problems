package com.jk.explore.problems.leetcode.p1044.v1;

import java.util.*;

public class LongestDuplicateSubstring {

    public String longestDupSubstring(String s) {
        int n = s.length(), best = 0, start = 0;
        int[] same = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i + 1; j < n; j++) {
                same[j] = s.charAt(i) == s.charAt(j) ? same[j + 1] + 1 : 0;
                if (same[j] > best) {
                    best = same[j];
                    start = i;
                }
            }
        }
        return s.substring(start, start + best);
    }
}
