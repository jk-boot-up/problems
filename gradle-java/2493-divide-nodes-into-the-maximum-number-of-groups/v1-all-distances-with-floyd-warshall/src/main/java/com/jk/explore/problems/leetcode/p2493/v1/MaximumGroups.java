package com.jk.explore.problems.leetcode.p2493.v1;

import java.util.Arrays;

public class MaximumGroups {

    public int magnificentSets(int n, int[][] edges) {
        int far = 1_000_000, total = 0;
        int[][] d = new int[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(d[i], far);
            d[i][i] = 0;
        }
        for (int[] e : edges) d[e[0] - 1][e[1] - 1] = d[e[1] - 1][e[0] - 1] = 1;
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++) d[i][j] = Math.min(d[i][j], d[i][k] + d[k][j]);
        boolean[] done = new boolean[n];
        for (int i = 0; i < n; i++) {
            for (int[] e : edges) if (d[i][e[0] - 1] < far && d[i][e[0] - 1] == d[i][e[1] - 1]) return -1;
            if (done[i]) continue;
            int longest = 0;
            for (int a = 0; a < n; a++) {
                if (d[i][a] == far) continue;
                done[a] = true;
                for (int x : d[a]) if (x < far) longest = Math.max(longest, x);
            }
            total += longest + 1;
        }
        return total;
    }
}
