package com.jk.explore.problems.leetcode.p0997.v1;

import java.util.*;

public class FindTheTownJudge {

    public int findJudge(int n, int[][] trust) {
        boolean[][] trusts = new boolean[n + 1][n + 1];
        for (int[] t : trust) trusts[t[0]][t[1]] = true;
        for (int judge = 1; judge <= n; judge++) {
            boolean fits = true;
            for (int other = 1; other <= n; other++)
                if (other != judge && (trusts[judge][other] || !trusts[other][judge])) fits = false;
            if (fits) return judge;
        }
        return -1;
    }
}
