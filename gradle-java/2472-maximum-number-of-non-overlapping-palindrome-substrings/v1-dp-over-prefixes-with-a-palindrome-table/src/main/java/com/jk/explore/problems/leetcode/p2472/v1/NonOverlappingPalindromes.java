package com.jk.explore.problems.leetcode.p2472.v1;

import java.util.*;

public class NonOverlappingPalindromes {

    public int maxPalindromes(String s, int k) {
        int n = s.length();
        boolean[][] pal = new boolean[n][n];
        int[] best = new int[n + 1];
        for (int j = 0; j < n; j++) {
            best[j + 1] = best[j];
            for (int i = j; i >= 0; i--) {
                pal[i][j] = s.charAt(i) == s.charAt(j) && (j - i < 2 || pal[i + 1][j - 1]);
                if (pal[i][j] && j - i + 1 >= k) best[j + 1] = Math.max(best[j + 1], best[i] + 1);
            }
        }
        return best[n];
    }
}
