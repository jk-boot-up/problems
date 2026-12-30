package com.jk.explore.problems.leetcode.p0864.v1;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class ShortestPathAllKeys {

    private String[] grid;
    private int all, best;

    public int shortestPathAllKeys(String[] grid) {
        this.grid = grid;
        all = 0;
        best = Integer.MAX_VALUE;
        int start = 0, n = grid[0].length();
        for (int i = 0; i < grid.length * n; i++) {
            char x = grid[i / n].charAt(i % n);
            if (x == '@') start = i;
            if (Character.isLowerCase(x)) all |= 1 << x - 'a';
        }
        collect(start, 0, 0);
        return best == Integer.MAX_VALUE ? -1 : best;
    }

    private void collect(int from, int keys, int steps) {
        if (keys == all) best = Math.min(best, steps);
        if (keys == all || steps >= best) return;
        int m = grid.length, n = grid[0].length();
        int[] distance = new int[m * n];
        Arrays.fill(distance, -1);
        distance[from] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(from));
        while (!queue.isEmpty()) {
            int at = queue.poll();
            char here = grid[at / n].charAt(at % n);
            if (Character.isLowerCase(here) && (keys >> here - 'a' & 1) == 0) {
                collect(at, keys | 1 << here - 'a', steps + distance[at]);
                continue; // passing a new key means collecting it
            }
            for (int d = 0; d < 4; d++) {
                int r = at / n + (d - 1) % 2, c = at % n + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || distance[r * n + c] >= 0) continue;
                char x = grid[r].charAt(c);
                if (x == '#' || Character.isUpperCase(x) && (keys >> x - 'A' & 1) == 0) continue;
                distance[r * n + c] = distance[at] + 1;
                queue.add(r * n + c);
            }
        }
    }
}
