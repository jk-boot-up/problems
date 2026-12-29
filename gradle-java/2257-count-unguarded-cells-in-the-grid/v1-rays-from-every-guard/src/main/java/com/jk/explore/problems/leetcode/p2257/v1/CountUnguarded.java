package com.jk.explore.problems.leetcode.p2257.v1;

import java.util.*;

public class CountUnguarded {

    public int countUnguarded(int m, int n, int[][] guards, int[][] walls) {
        char[][] grid = new char[m][n];
        for (int[] g : guards) grid[g[0]][g[1]] = 'G';
        for (int[] w : walls) grid[w[0]][w[1]] = 'W';
        int free = m * n - guards.length - walls.length;
        int[][] directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (int[] g : guards) {
            for (int[] d : directions) {
                for (int r = g[0] + d[0], c = g[1] + d[1]; r >= 0 && c >= 0 && r < m && c < n; r += d[0], c += d[1]) {
                    if (grid[r][c] == 'G' || grid[r][c] == 'W') break;
                    if (grid[r][c] == 0) free--;
                    grid[r][c] = 's';
                }
            }
        }
        return free;
    }
}
