package com.jk.explore.problems.leetcode.p2467.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class MostProfitablePath {

    private int[] parent, depth;

    public int mostProfitablePath(int[][] edges, int bob, int[] amount) {
        int n = amount.length, best = Integer.MIN_VALUE;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        parent = new int[n];
        depth = new int[n];
        explore(next, 0, -1);
        int[] bobTime = new int[n];
        Arrays.fill(bobTime, n);
        for (int node = bob, t = 0; node >= 0; node = parent[node]) bobTime[node] = t++;
        for (int leaf = 1; leaf < n; leaf++) {
            if (next.get(leaf).size() > 1) continue;
            int income = 0;
            for (int node = leaf; node >= 0; node = parent[node]) {
                if (depth[node] < bobTime[node]) income += amount[node];
                else if (depth[node] == bobTime[node]) income += amount[node] / 2;
            }
            best = Math.max(best, income);
        }
        return best;
    }

    private void explore(List<List<Integer>> next, int node, int from) {
        parent[node] = from;
        if (from >= 0) depth[node] = depth[from] + 1;
        for (int to : next.get(node)) if (to != from) explore(next, to, node);
    }
}
