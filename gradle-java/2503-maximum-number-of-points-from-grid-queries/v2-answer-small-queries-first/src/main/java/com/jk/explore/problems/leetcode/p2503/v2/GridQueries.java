package com.jk.explore.problems.leetcode.p2503.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class GridQueries {

    public int[] maxPoints(int[][] grid, int[] queries) {
        int m = grid.length, n = grid[0].length, points = 0;
        Integer[] order = new Integer[queries.length];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> queries[i]));
        int[] out = new int[queries.length];
        boolean[][] seen = new boolean[m][n];
        PriorityQueue<int[]> border = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        border.add(new int[]{grid[0][0], 0, 0});
        seen[0][0] = true;
        for (int q : order) {
            while (!border.isEmpty() && border.peek()[0] < queries[q]) {
                int[] cell = border.poll();
                points++;
                for (int d = 0; d < 4; d++) {
                    int r = cell[1] + (d - 1) % 2, c = cell[2] + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                    seen[r][c] = true;
                    border.add(new int[]{grid[r][c], r, c});
                }
            }
            out[q] = points;
        }
        return out;
    }
}
