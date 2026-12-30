package com.jk.explore.problems.leetcode.p2608.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class ShortestCycle {

    public int findShortestCycle(int n, int[][] edges) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        int best = Integer.MAX_VALUE;
        for (int[] e : edges) {
            int way = distance(graph, e[0], e[1]);
            if (way > 0) best = Math.min(best, way + 1);
        }
        return best == Integer.MAX_VALUE ? -1 : best;
    }

    private int distance(List<List<Integer>> graph, int a, int b) {
        int[] dist = new int[graph.size()];
        Arrays.fill(dist, -1);
        dist[a] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(a));
        while (!queue.isEmpty()) {
            int u = queue.poll();
            for (int v : graph.get(u)) {
                if (dist[v] >= 0 || u == a && v == b) continue; // the edge itself is not allowed
                dist[v] = dist[u] + 1;
                queue.add(v);
            }
        }
        return dist[b];
    }
}
