package com.jk.explore.problems.leetcode.p2812.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;
import java.util.PriorityQueue;

public class SafestPathInGrid {

    public int maximumSafenessFactor(List<List<Integer>> grid) {
        int n = grid.size();
        int[] d = {0, 1, 0, -1, 0};
        int[][] far = new int[n][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                far[r][c] = grid.get(r).get(c) == 1 ? 0 : -1;
                if (far[r][c] == 0) queue.add(new int[]{r, c});
            }
        }
        while (!queue.isEmpty()) {
            int[] q = queue.poll();
            for (int i = 0; i < 4; i++) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || far[r][c] >= 0) continue;
                far[r][c] = far[q[0]][q[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(b[2], a[2]));
        boolean[][] seen = new boolean[n][n];
        heap.add(new int[]{0, 0, far[0][0]});
        seen[0][0] = true;
        while (true) {
            int[] q = heap.poll();
            if (q[0] == n - 1 && q[1] == n - 1) return q[2];
            for (int i = 0; i < 4; i++) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                heap.add(new int[]{r, c, Math.min(q[2], far[r][c])});
            }
        }
    }
}
