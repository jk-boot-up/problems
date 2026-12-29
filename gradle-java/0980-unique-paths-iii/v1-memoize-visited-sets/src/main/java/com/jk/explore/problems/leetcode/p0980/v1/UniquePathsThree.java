package com.jk.explore.problems.leetcode.p0980.v1;

import java.util.*;

public class UniquePathsThree {

    private MyHashMap<Integer, Integer> memo;
    private int[][] grid;
    private int all;

    public int uniquePathsIII(int[][] grid) {
        this.grid = grid;
        memo = new MyHashMap<>();
        all = 0;
        int start = 0;
        for (int i = 0; i < grid.length * grid[0].length; i++) {
            int x = grid[i / grid[0].length][i % grid[0].length];
            if (x >= 0) all |= 1 << i;
            if (x == 1) start = i;
        }
        return ways(start, 1 << start);
    }

    private int ways(int cell, int seen) {
        int m = grid.length, n = grid[0].length, r = cell / n, c = cell % n;
        if (grid[r][c] == 2) return seen == all ? 1 : 0;
        int key = seen << 5 | cell;
        if (memo.containsKey(key)) return memo.get(key);
        int sum = 0;
        int[][] next = {{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}};
        for (int[] p : next) {
            if (p[0] < 0 || p[1] < 0 || p[0] == m || p[1] == n) continue;
            int to = p[0] * n + p[1];
            if ((all >> to & 1) == 1 && (seen >> to & 1) == 0) sum += ways(to, seen | 1 << to);
        }
        memo.put(key, sum);
        return sum;
    }
}
