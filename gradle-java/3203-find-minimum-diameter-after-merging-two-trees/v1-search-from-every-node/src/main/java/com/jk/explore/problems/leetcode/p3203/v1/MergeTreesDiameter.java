package com.jk.explore.problems.leetcode.p3203.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class MergeTreesDiameter {

    public int minimumDiameterAfterMerge(int[][] edges1, int[][] edges2) {
        int[] a = radiusAndDiameter(edges1), b = radiusAndDiameter(edges2);
        return Math.max(Math.max(a[1], b[1]), a[0] + 1 + b[0]);
    }

    private int[] radiusAndDiameter(int[][] edges) {
        int n = edges.length + 1, radius = n, diameter = 0;
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        for (int start = 0; start < n; start++) {
            int far = 0;
            Deque<int[]> queue = new ArrayDeque<>(); // node, parent, distance
            queue.add(new int[]{start, -1, 0});
            while (!queue.isEmpty()) {
                int[] p = queue.poll();
                far = p[2];
                for (int to : next.get(p[0])) if (to != p[1]) queue.add(new int[]{to, p[0], p[2] + 1});
            }
            radius = Math.min(radius, far);
            diameter = Math.max(diameter, far);
        }
        return new int[]{radius, diameter};
    }
}
