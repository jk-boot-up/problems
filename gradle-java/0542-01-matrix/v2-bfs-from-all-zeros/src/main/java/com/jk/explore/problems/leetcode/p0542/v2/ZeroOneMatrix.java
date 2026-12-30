package com.jk.explore.problems.leetcode.p0542.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class ZeroOneMatrix {

    public int[][] updateMatrix(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        int[][] d = new int[m][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                d[r][c] = mat[r][c] == 0 ? 0 : -1;
                if (d[r][c] == 0) queue.add(new int[]{r, c});
            }
        }
        int[] step = {0, 1, 0, -1, 0};
        while (!queue.isEmpty()) {
            int[] q = queue.poll();
            for (int i = 0; i < 4; i++) {
                int r = q[0] + step[i], c = q[1] + step[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || d[r][c] >= 0) continue;
                d[r][c] = d[q[0]][q[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        return d;
    }
}
