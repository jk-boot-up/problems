package com.jk.explore.problems.leetcode.p1926.v1;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;

public class NearestExit {

    public int nearestExit(char[][] maze, int[] entrance) {
        int m = maze.length, n = maze[0].length, goal = entrance[0] * n + entrance[1];
        int[] distance = new int[m * n];
        Arrays.fill(distance, -1);
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < m * n; i++) {
            int r = i / n, c = i % n;
            boolean border = r == 0 || c == 0 || r == m - 1 || c == n - 1;
            if (!border || maze[r][c] == '+' || i == goal) continue;
            distance[i] = 0;
            queue.add(i);
        }
        while (!queue.isEmpty()) {
            int cell = queue.poll();
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || maze[r][c] == '+' || distance[r * n + c] >= 0) continue;
                distance[r * n + c] = distance[cell] + 1;
                queue.add(r * n + c);
            }
        }
        return distance[goal];
    }
}
