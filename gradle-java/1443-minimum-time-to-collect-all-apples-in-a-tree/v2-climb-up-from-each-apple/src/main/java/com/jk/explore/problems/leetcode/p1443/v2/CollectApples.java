package com.jk.explore.problems.leetcode.p1443.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class CollectApples {

    public int minTime(int n, int[][] edges, List<Boolean> hasApple) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        int[] parent = new int[n];
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        while (!queue.isEmpty()) {
            int u = queue.poll();
            for (int v : graph.get(u)) {
                if (v == parent[u]) continue;
                parent[v] = u;
                queue.add(v);
            }
        }
        boolean[] marked = new boolean[n];
        marked[0] = true;
        int time = 0;
        for (int i = 0; i < n; i++) {
            if (!hasApple.get(i)) continue;
            for (int u = i; !marked[u]; u = parent[u]) {
                marked[u] = true;
                time += 2;
            }
        }
        return time;
    }
}
