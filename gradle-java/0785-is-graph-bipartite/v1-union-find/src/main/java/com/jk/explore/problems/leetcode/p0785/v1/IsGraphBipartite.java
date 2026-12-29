package com.jk.explore.problems.leetcode.p0785.v1;

import java.util.*;

public class IsGraphBipartite {

    public boolean isBipartite(int[][] graph) {
        int[] parent = new int[graph.length];
        for (int i = 0; i < parent.length; i++) parent[i] = i;
        for (int node = 0; node < graph.length; node++) {
            for (int next : graph[node]) {
                if (find(parent, node) == find(parent, next)) return false;
                parent[find(parent, next)] = find(parent, graph[node][0]);
            }
        }
        return true;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
