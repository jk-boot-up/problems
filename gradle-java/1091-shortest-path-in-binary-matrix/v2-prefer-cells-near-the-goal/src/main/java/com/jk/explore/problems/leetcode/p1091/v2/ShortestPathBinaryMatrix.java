package com.jk.explore.problems.leetcode.p1091.v2;

import java.util.Comparator;
import java.util.PriorityQueue;

public class ShortestPathBinaryMatrix {

    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        int[][] length = new int[n][n];
        length[0][0] = 1;
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(x -> x[0]));
        heap.add(new int[]{n, 0, 0, 1});
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int r = top[1], c = top[2], steps = top[3];
            if (r == n - 1 && c == n - 1) return steps;
            if (steps > length[r][c]) continue;
            for (int a = Math.max(0, r - 1); a <= Math.min(n - 1, r + 1); a++) {
                for (int b = Math.max(0, c - 1); b <= Math.min(n - 1, c + 1); b++) {
                    if (grid[a][b] == 1 || length[a][b] > 0 && length[a][b] <= steps + 1) continue;
                    length[a][b] = steps + 1;
                    heap.add(new int[]{steps + 1 + Math.max(n - 1 - a, n - 1 - b), a, b, steps + 1});
                }
            }
        }
        return -1;
    }
}
