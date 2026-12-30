package com.jk.explore.problems.leetcode.p1857.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class LargestColorValue {

    public int largestPathValue(String colors, int[][] edges) {
        int n = colors.length(), done = 0, best = 0;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        int[] open = new int[n];
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            open[e[1]]++;
        }
        int[][] count = new int[n][26];
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (open[i] == 0) queue.add(i);
        while (!queue.isEmpty()) {
            int u = queue.poll();
            done++;
            best = Math.max(best, ++count[u][colors.charAt(u) - 'a']);
            for (int v : next.get(u)) {
                for (int c = 0; c < 26; c++) count[v][c] = Math.max(count[v][c], count[u][c]);
                if (--open[v] == 0) queue.add(v);
            }
        }
        return done == n ? best : -1;
    }
}
