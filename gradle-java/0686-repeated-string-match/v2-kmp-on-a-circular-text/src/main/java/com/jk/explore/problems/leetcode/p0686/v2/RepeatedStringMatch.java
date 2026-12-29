package com.jk.explore.problems.leetcode.p0686.v2;

import java.util.*;

public class RepeatedStringMatch {

    public int repeatedStringMatch(String a, String b) {
        int n = a.length(), m = b.length();
        int[] border = new int[m];
        for (int i = 1, k = 0; i < m; i++) {
            while (k > 0 && b.charAt(i) != b.charAt(k)) k = border[k - 1];
            if (b.charAt(i) == b.charAt(k)) k++;
            border[i] = k;
        }
        for (int i = 0, k = 0; i - k < n; i++) {
            char c = a.charAt(i % n);
            while (k > 0 && c != b.charAt(k)) k = border[k - 1];
            if (c == b.charAt(k)) k++;
            if (k == m) return i / n + 1;
        }
        return -1;
    }
}
