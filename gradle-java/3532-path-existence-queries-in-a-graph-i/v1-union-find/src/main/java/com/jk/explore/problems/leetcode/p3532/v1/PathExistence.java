package com.jk.explore.problems.leetcode.p3532.v1;

import java.util.*;

public class PathExistence {

    public boolean[] pathExistenceQueries(int n, int[] nums, int maxDiff, int[][] queries) {
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int i = 1; i < n; i++) if (nums[i] - nums[i - 1] <= maxDiff) parent[find(parent, i)] = find(parent, i - 1);
        boolean[] out = new boolean[queries.length];
        for (int i = 0; i < out.length; i++) out[i] = find(parent, queries[i][0]) == find(parent, queries[i][1]);
        return out;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
