package com.jk.explore.problems.leetcode.p2858.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class MinEdgeReversals {

    public int[] minEdgeReversals(int n, int[][] edges) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[]{e[1], 0});
            adj.get(e[1]).add(new int[]{e[0], 1}); // going against the edge costs one reversal
        }
        int[] order = new int[n], parent = new int[n], answer = new int[n], cost = new int[n];
        Arrays.fill(parent, -1);
        for (int i = 0, size = 1; i < size; i++) {
            int u = order[i];
            for (int[] e : adj.get(u)) {
                if (e[0] == parent[u]) continue;
                parent[e[0]] = u;
                cost[e[0]] = e[1];
                answer[0] += e[1];
                order[size++] = e[0];
            }
        }
        for (int i = 1; i < n; i++) {
            int v = order[i];
            answer[v] = answer[parent[v]] + (cost[v] == 0 ? 1 : -1);
        }
        return answer;
    }
}
