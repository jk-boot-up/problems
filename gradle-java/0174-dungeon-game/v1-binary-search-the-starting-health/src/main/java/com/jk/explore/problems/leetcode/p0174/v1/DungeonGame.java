package com.jk.explore.problems.leetcode.p0174.v1;

import java.util.*;

public class DungeonGame {

    public int calculateMinimumHP(int[][] dungeon) {
        int lo = 1, hi = 1000 * (dungeon.length + dungeon[0].length) + 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (survives(dungeon, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean survives(int[][] d, int start) {
        int n = d[0].length;
        int[] health = new int[n]; // 0 means no living path
        for (int r = 0; r < d.length; r++) {
            for (int c = 0; c < n; c++) {
                int before = r == 0 && c == 0 ? start : Math.max(health[c], c > 0 ? health[c - 1] : 0);
                health[c] = before > 0 ? Math.max(0, before + d[r][c]) : 0;
            }
        }
        return health[n - 1] > 0;
    }
}
