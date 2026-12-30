package com.jk.explore.problems.leetcode.p0365.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class WaterAndJug {

    public boolean canMeasureWater(int x, int y, int target) {
        boolean[][] seen = new boolean[x + 1][y + 1];
        Deque<int[]> queue = new ArrayDeque<>(List.of(new int[]{0, 0}));
        seen[0][0] = true;
        while (!queue.isEmpty()) {
            int[] s = queue.poll();
            int a = s[0], b = s[1];
            if (a + b == target) return true;
            int right = Math.min(a, y - b), left = Math.min(b, x - a);
            int[][] next = {{x, b}, {a, y}, {0, b}, {a, 0}, {a - right, b + right}, {a + left, b - left}};
            for (int[] t : next) {
                if (seen[t[0]][t[1]]) continue;
                seen[t[0]][t[1]] = true;
                queue.add(t);
            }
        }
        return false;
    }
}
