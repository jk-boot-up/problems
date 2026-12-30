package com.jk.explore.problems.leetcode.p0310.v1;

import java.util.ArrayList;
import java.util.List;

public class MinimumHeightTrees {

    private List<List<Integer>> adj;

    public List<Integer> findMinHeightTrees(int n, int[][] edges) {
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        List<Integer> best = new ArrayList<>();
        int lowest = n;
        for (int i = 0; i < n; i++) {
            int h = height(i, -1);
            if (h < lowest) {
                lowest = h;
                best.clear();
            }
            if (h == lowest) best.add(i);
        }
        return best;
    }

    private int height(int x, int parent) {
        int h = 0;
        for (int y : adj.get(x)) if (y != parent) h = Math.max(h, 1 + height(y, x));
        return h;
    }
}
