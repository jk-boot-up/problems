package com.jk.explore.problems.leetcode.p1312.v1;

import java.util.*;

public class PalindromeInsertions {

    public int minInsertions(String s) {
        int n = s.length();
        int[][] common = new int[n + 1][n + 1];
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                if (s.charAt(i - 1) == s.charAt(n - j)) common[i][j] = common[i - 1][j - 1] + 1;
                else common[i][j] = Math.max(common[i - 1][j], common[i][j - 1]);
            }
        }
        return n - common[n][n];
    }
}
