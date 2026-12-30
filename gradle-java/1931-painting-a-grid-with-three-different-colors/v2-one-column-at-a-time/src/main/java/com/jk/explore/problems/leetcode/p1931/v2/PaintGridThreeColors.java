package com.jk.explore.problems.leetcode.p1931.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class PaintGridThreeColors {

    public int colorTheGrid(int m, int n) {
        List<int[]> columns = new ArrayList<>();
        build(new int[m], 0, columns);
        int c = columns.size();
        boolean[][] fits = new boolean[c][c];
        for (int a = 0; a < c; a++) {
            for (int b = 0; b < c; b++) {
                fits[a][b] = true;
                for (int r = 0; r < m; r++) fits[a][b] &= columns.get(a)[r] != columns.get(b)[r];
            }
        }
        long[] ways = new long[c];
        Arrays.fill(ways, 1);
        for (int column = 1; column < n; column++) {
            long[] next = new long[c];
            for (int a = 0; a < c; a++) {
                for (int b = 0; b < c; b++) if (fits[a][b]) next[a] += ways[b];
                next[a] %= 1_000_000_007;
            }
            ways = next;
        }
        long total = 0;
        for (long w : ways) total += w;
        return (int) (total % 1_000_000_007);
    }

    private void build(int[] column, int r, List<int[]> out) {
        if (r == column.length) {
            out.add(column.clone());
            return;
        }
        for (int color = 0; color < 3; color++) {
            if (r > 0 && column[r - 1] == color) continue;
            column[r] = color;
            build(column, r + 1, out);
        }
    }
}
