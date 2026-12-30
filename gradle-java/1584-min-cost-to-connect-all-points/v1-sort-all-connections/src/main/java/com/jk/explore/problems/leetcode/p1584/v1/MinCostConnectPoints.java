package com.jk.explore.problems.leetcode.p1584.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class MinCostConnectPoints {

    public int minCostConnectPoints(int[][] points) {
        int n = points.length, total = 0;
        List<int[]> pairs = new ArrayList<>();
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                pairs.add(new int[]{Math.abs(points[i][0] - points[j][0]) + Math.abs(points[i][1] - points[j][1]), i, j});
        pairs.sort(Comparator.comparingInt(p -> p[0]));
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int[] p : pairs) {
            int a = find(parent, p[1]), b = find(parent, p[2]);
            if (a == b) continue;
            parent[a] = b;
            total += p[0];
        }
        return total;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
