package com.jk.explore.problems.leetcode.p2467.v2;

import java.util.ArrayList;
import java.util.List;

public class MostProfitablePath {

    public int mostProfitablePath(int[][] edges, int bob, int[] amount) {
        int n = amount.length;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] parent = new int[n], depth = new int[n], order = new int[n], income = amount.clone();
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; i++) {
            for (int to : next.get(order[i])) {
                if (to == parent[order[i]]) continue;
                parent[to] = order[i];
                depth[to] = depth[order[i]] + 1;
                order[found++] = to;
            }
        }
        for (int node = bob, time = 0; time <= depth[node]; node = parent[node], time++) {
            income[node] = time < depth[node] ? 0 : income[node] / 2;
            if (node == 0) break;
        }
        int best = Integer.MIN_VALUE;
        for (int node : order) {
            if (node == 0) continue;
            income[node] += income[parent[node]];
            if (next.get(node).size() == 1) best = Math.max(best, income[node]);
        }
        return best;
    }
}
