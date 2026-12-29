package com.jk.explore.problems.leetcode.p1219.v2;

import java.util.*;

public class PathWithMaximumGold {

    private int[][] number;
    private MyHashMap<Integer, Integer> memo;

    public int getMaximumGold(int[][] grid) {
        number = new int[grid.length][grid[0].length];
        memo = new MyHashMap<>();
        int k = 0, best = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++) if (grid[r][c] > 0) number[r][c] = k++;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++) best = Math.max(best, collect(grid, r, c, 0));
        return best;
    }

    private int collect(int[][] grid, int r, int c, int used) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] == 0) return 0;
        int bit = 1 << number[r][c];
        if ((used & bit) != 0) return 0;
        int key = used * 32 + number[r][c];
        Integer known = memo.get(key);
        if (known != null) return known;
        int now = used | bit;
        int best = Math.max(Math.max(collect(grid, r + 1, c, now), collect(grid, r - 1, c, now)),
                Math.max(collect(grid, r, c + 1, now), collect(grid, r, c - 1, now)));
        memo.put(key, grid[r][c] + best);
        return grid[r][c] + best;
    }
}
