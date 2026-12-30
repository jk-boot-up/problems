package com.jk.explore.problems.leetcode.p3203.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class MergeTreesDiameter {

    public int minimumDiameterAfterMerge(int[][] edges1, int[][] edges2) {
        int a = diameter(edges1), b = diameter(edges2);
        return Math.max(Math.max(a, b), (a + 1) / 2 + (b + 1) / 2 + 1);
    }

    private int diameter(int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i <= edges.length; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] end = farthest(next, 0);
        return farthest(next, end[0])[1];
    }

    private int[] farthest(List<List<Integer>> next, int start) {
        int[] distance = new int[next.size()];
        Arrays.fill(distance, -1);
        distance[start] = 0;
        Deque<Integer> queue = new ArrayDeque<>(List.of(start));
        int node = start;
        while (!queue.isEmpty()) {
            node = queue.poll();
            for (int to : next.get(node)) {
                if (distance[to] >= 0) continue;
                distance[to] = distance[node] + 1;
                queue.add(to);
            }
        }
        return new int[]{node, distance[node]};
    }
}
