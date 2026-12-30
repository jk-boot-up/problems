package com.jk.explore.problems.leetcode.p0174.v2;

import java.util.Arrays;

public class DungeonGame {

    public int calculateMinimumHP(int[][] dungeon) {
        int n = dungeon[0].length;
        int[] need = new int[n + 1];
        Arrays.fill(need, Integer.MAX_VALUE);
        need[n - 1] = 1;
        for (int r = dungeon.length - 1; r >= 0; r--)
            for (int c = n - 1; c >= 0; c--)
                need[c] = Math.max(1, Math.min(need[c], need[c + 1]) - dungeon[r][c]);
        return need[0];
    }
}
