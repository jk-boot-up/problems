package com.jk.explore.problems.leetcode.p2065.v1;

import java.util.ArrayList;
import java.util.List;

public class MaximumPathQuality {

    private List<List<int[]>> graph;
    private int best;

    public int maximalPathQuality(int[] values, int[][] edges, int maxTime) {
        graph = new ArrayList<>();
        best = 0;
        for (int i = 0; i < values.length; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        walk(values.clone(), 0, maxTime, 0);
        return best;
    }

    private void walk(int[] values, int u, int left, int quality) {
        int value = values[u];
        values[u] = 0; // the value counts only once
        quality += value;
        if (u == 0) best = Math.max(best, quality);
        for (int[] e : graph.get(u)) if (e[1] <= left) walk(values, e[0], left - e[1], quality);
        values[u] = value;
    }
}
