package com.jk.explore.problems.leetcode.p0802.v2;

import java.util.ArrayList;
import java.util.List;

public class EventualSafeStates {

    public List<Integer> eventualSafeNodes(int[][] graph) {
        int[] color = new int[graph.length]; // 0 new, 1 on the path or unsafe, 2 safe
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < graph.length; i++) if (safe(graph, i, color)) out.add(i);
        return out;
    }

    private boolean safe(int[][] graph, int u, int[] color) {
        if (color[u] > 0) return color[u] == 2;
        color[u] = 1;
        for (int v : graph[u]) if (!safe(graph, v, color)) return false;
        color[u] = 2;
        return true;
    }
}
