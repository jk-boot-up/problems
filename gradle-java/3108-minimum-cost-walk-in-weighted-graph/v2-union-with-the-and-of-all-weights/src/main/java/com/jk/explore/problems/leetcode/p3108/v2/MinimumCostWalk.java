package com.jk.explore.problems.leetcode.p3108.v2;

import java.util.Arrays;

public class MinimumCostWalk {

    public int[] minimumCost(int n, int[][] edges, int[][] query) {
        int[] parent = new int[n], cost = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        Arrays.fill(cost, -1); // all bits set
        for (int[] e : edges) {
            int a = find(parent, e[0]), b = find(parent, e[1]);
            parent[a] = b;
            cost[b] &= cost[a] & e[2];
        }
        int[] out = new int[query.length];
        for (int i = 0; i < out.length; i++) {
            int a = find(parent, query[i][0]);
            out[i] = a == find(parent, query[i][1]) ? cost[a] : -1;
        }
        return out;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
