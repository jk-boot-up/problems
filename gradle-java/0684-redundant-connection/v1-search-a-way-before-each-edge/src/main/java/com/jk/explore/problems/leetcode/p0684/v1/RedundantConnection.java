package com.jk.explore.problems.leetcode.p0684.v1;

import java.util.ArrayList;
import java.util.List;

public class RedundantConnection {

    public int[] findRedundantConnection(int[][] edges) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i <= edges.length; i++) graph.add(new ArrayList<>());
        for (int[] edge : edges) {
            if (connected(graph, edge[0], edge[1], new boolean[graph.size()])) return edge;
            graph.get(edge[0]).add(edge[1]);
            graph.get(edge[1]).add(edge[0]);
        }
        return new int[0];
    }

    private boolean connected(List<List<Integer>> graph, int node, int goal, boolean[] seen) {
        if (node == goal) return true;
        seen[node] = true;
        for (int next : graph.get(node)) if (!seen[next] && connected(graph, next, goal, seen)) return true;
        return false;
    }
}
