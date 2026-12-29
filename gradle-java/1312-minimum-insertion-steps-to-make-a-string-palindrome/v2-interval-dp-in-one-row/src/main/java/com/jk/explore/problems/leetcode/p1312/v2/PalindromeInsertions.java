package com.jk.explore.problems.leetcode.p1312.v2;

import java.util.*;

public class PalindromeInsertions {

    public int minInsertions(String s) {
        int n = s.length();
        int[] steps = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int diagonal = 0; // steps(i + 1, j - 1)
            for (int j = i + 1; j < n; j++) {
                int old = steps[j];
                steps[j] = s.charAt(i) == s.charAt(j) ? diagonal : 1 + Math.min(old, steps[j - 1]);
                diagonal = old;
            }
        }
        return steps[n - 1];
    }
}
