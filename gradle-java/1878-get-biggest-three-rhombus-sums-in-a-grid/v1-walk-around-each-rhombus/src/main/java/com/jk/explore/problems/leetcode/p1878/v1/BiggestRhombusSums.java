package com.jk.explore.problems.leetcode.p1878.v1;

import java.util.TreeSet;

public class BiggestRhombusSums {

    public int[] getBiggestThree(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        TreeSet<Integer> best = new TreeSet<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                for (int s = 0; s <= Math.min(Math.min(r, m - 1 - r), Math.min(c, n - 1 - c)); s++) {
                    int sum = s == 0 ? grid[r][c] : 0;
                    for (int i = 0; i < s; i++)
                        sum += grid[r - s + i][c + i] + grid[r + i][c + s - i] + grid[r + s - i][c - i] + grid[r - i][c - s + i];
                    best.add(sum);
                    if (best.size() > 3) best.pollFirst();
                }
            }
        }
        return best.descendingSet().stream().mapToInt(Integer::intValue).toArray();
    }
}
