package com.jk.explore.problems.leetcode.p0474.v2;

import java.util.*;

public class OnesAndZeroes {

    public int findMaxForm(String[] strs, int m, int n) {
        int[][] best = new int[m + 1][n + 1];
        for (String s : strs) {
            int zeros = 0;
            for (char c : s.toCharArray()) if (c == '0') zeros++;
            int ones = s.length() - zeros;
            for (int i = m; i >= zeros; i--)
                for (int j = n; j >= ones; j--) best[i][j] = Math.max(best[i][j], best[i - zeros][j - ones] + 1);
        }
        return best[m][n];
    }
}
