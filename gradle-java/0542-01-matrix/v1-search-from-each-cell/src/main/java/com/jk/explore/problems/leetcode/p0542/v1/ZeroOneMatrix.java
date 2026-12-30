package com.jk.explore.problems.leetcode.p0542.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class ZeroOneMatrix {

    public int[][] updateMatrix(int[][] mat) {
        int[][] d = new int[mat.length][mat[0].length];
        for (int r = 0; r < mat.length; r++) for (int c = 0; c < mat[0].length; c++) d[r][c] = nearest(mat, r, c);
        return d;
    }

    private int nearest(int[][] mat, int r0, int c0) {
        boolean[][] seen = new boolean[mat.length][mat[0].length];
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{r0, c0, 0});
        while (true) {
            int[] q = queue.poll();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == mat.length || c == mat[0].length || seen[r][c]) continue;
            if (mat[r][c] == 0) return q[2];
            seen[r][c] = true;
            queue.add(new int[]{r + 1, c, q[2] + 1});
            queue.add(new int[]{r - 1, c, q[2] + 1});
            queue.add(new int[]{r, c + 1, q[2] + 1});
            queue.add(new int[]{r, c - 1, q[2] + 1});
        }
    }
}
