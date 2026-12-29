package com.jk.explore.problems.leetcode.p0583.v1;

import java.util.*;

public class DeleteOperationTwoStrings {

    public int minDistance(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        int[][] deletions = new int[m + 1][n + 1];
        for (int i = 0; i <= m; i++) {
            for (int j = 0; j <= n; j++) {
                if (i == 0 || j == 0) deletions[i][j] = i + j;
                else if (word1.charAt(i - 1) == word2.charAt(j - 1)) deletions[i][j] = deletions[i - 1][j - 1];
                else deletions[i][j] = 1 + Math.min(deletions[i - 1][j], deletions[i][j - 1]);
            }
        }
        return deletions[m][n];
    }
}
