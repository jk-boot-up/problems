package com.jk.explore.problems.leetcode.p1443.v1;

import java.util.ArrayList;
import java.util.List;

public class CollectApples {

    public int minTime(int n, int[][] edges, List<Boolean> hasApple) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        return time(graph, hasApple, 0, -1);
    }

    private int time(List<List<Integer>> graph, List<Boolean> hasApple, int node, int parent) {
        int total = 0;
        for (int child : graph.get(node)) {
            if (child == parent) continue;
            int inside = time(graph, hasApple, child, node);
            if (inside > 0 || hasApple.get(child)) total += inside + 2;
        }
        return total;
    }
}
