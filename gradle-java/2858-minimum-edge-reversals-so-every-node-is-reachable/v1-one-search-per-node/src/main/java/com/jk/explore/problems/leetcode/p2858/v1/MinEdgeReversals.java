package com.jk.explore.problems.leetcode.p2858.v1;

import java.util.ArrayList;
import java.util.List;

public class MinEdgeReversals {

    private List<List<int[]>> adj;

    public int[] minEdgeReversals(int n, int[][] edges) {
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[]{e[1], 0});
            adj.get(e[1]).add(new int[]{e[0], 1});
        }
        int[] answer = new int[n];
        for (int i = 0; i < n; i++) answer[i] = walk(i, -1);
        return answer;
    }

    private int walk(int u, int parent) {
        int cost = 0;
        for (int[] e : adj.get(u)) if (e[0] != parent) cost += e[1] + walk(e[0], u);
        return cost;
    }
}
