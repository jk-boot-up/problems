package com.jk.explore.problems.leetcode.p1192.v2;

import java.util.ArrayList;
import java.util.List;

public class CriticalConnections {

    private List<List<Integer>> adj;
    private int[] order, low;
    private int time;
    private List<List<Integer>> bridges;

    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> c : connections) {
            adj.get(c.get(0)).add(c.get(1));
            adj.get(c.get(1)).add(c.get(0));
        }
        order = new int[n];
        low = new int[n];
        time = 0;
        bridges = new ArrayList<>();
        dfs(0, -1);
        return bridges;
    }

    private void dfs(int u, int parent) {
        order[u] = low[u] = ++time;
        for (int v : adj.get(u)) {
            if (v == parent) continue;
            if (order[v] == 0) dfs(v, u);
            low[u] = Math.min(low[u], low[v]);
            if (low[v] > order[u]) bridges.add(List.of(u, v));
        }
    }
}
