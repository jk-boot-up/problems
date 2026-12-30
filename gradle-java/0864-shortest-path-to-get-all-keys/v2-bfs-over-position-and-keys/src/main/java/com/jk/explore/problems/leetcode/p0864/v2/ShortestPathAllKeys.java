package com.jk.explore.problems.leetcode.p0864.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class ShortestPathAllKeys {

    public int shortestPathAllKeys(String[] grid) {
        int m = grid.length, n = grid[0].length(), all = 0;
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char x = grid[r].charAt(c);
                if (x == '@') queue.add(new int[]{r, c, 0});
                if (Character.isLowerCase(x)) all |= 1 << x - 'a';
            }
        }
        boolean[][][] seen = new boolean[m][n][all + 1];
        int[][] directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (int steps = 1; !queue.isEmpty(); steps++) {
            for (int left = queue.size(); left > 0; left--) {
                int[] s = queue.poll();
                for (int[] d : directions) {
                    int r = s[0] + d[0], c = s[1] + d[1], keys = s[2];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r].charAt(c) == '#') continue;
                    char x = grid[r].charAt(c);
                    if (Character.isUpperCase(x) && (keys >> x - 'A' & 1) == 0) continue;
                    if (Character.isLowerCase(x)) keys |= 1 << x - 'a';
                    if (keys == all) return steps;
                    if (seen[r][c][keys]) continue;
                    seen[r][c][keys] = true;
                    queue.add(new int[]{r, c, keys});
                }
            }
        }
        return -1;
    }
}
