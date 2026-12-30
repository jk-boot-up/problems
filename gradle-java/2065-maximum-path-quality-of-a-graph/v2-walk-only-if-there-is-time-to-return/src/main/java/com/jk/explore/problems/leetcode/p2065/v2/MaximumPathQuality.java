package com.jk.explore.problems.leetcode.p2065.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.PriorityQueue;

public class MaximumPathQuality {

    private List<List<int[]>> graph;
    private int[] values, home, visits;
    private int best;

    public int maximalPathQuality(int[] values, int[][] edges, int maxTime) {
        int n = values.length;
        this.values = values;
        graph = new ArrayList<>();
        best = 0;
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        home = new int[n];
        Arrays.fill(home, Integer.MAX_VALUE / 2);
        PriorityQueue<int[]> queue = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        queue.add(new int[]{0, 0});
        while (!queue.isEmpty()) {
            int[] top = queue.poll();
            if (home[top[0]] <= top[1]) continue;
            home[top[0]] = top[1];
            for (int[] e : graph.get(top[0])) queue.add(new int[]{e[0], top[1] + e[1]});
        }
        visits = new int[n];
        walk(0, maxTime, 0);
        return best;
    }

    private void walk(int u, int left, int quality) {
        if (visits[u]++ == 0) quality += values[u];
        best = Math.max(best, quality); // the way home always fits
        for (int[] e : graph.get(u)) if (left - e[1] >= home[e[0]]) walk(e[0], left - e[1], quality);
        visits[u]--;
    }
}
