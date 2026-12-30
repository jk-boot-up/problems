package com.jk.explore.problems.leetcode.p0310.v2;

import java.util.ArrayList;
import java.util.List;

public class MinimumHeightTrees {

    public List<Integer> findMinHeightTrees(int n, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] degree = new int[n];
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
            degree[e[0]]++;
            degree[e[1]]++;
        }
        List<Integer> leaves = new ArrayList<>();
        for (int i = 0; i < n; i++) if (degree[i] <= 1) leaves.add(i);
        for (int left = n; left > 2; ) {
            left -= leaves.size();
            List<Integer> next = new ArrayList<>();
            for (int x : leaves) for (int y : adj.get(x)) if (--degree[y] == 1) next.add(y);
            leaves = next;
        }
        return leaves;
    }
}
