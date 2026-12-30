package com.jk.explore.problems.leetcode.p1928.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.PriorityQueue;

public class MinCostInTime {

    public int minCost(int maxTime, int[][] edges, int[] passingFees) {
        int n = passingFees.length;
        List<List<int[]>> roads = new ArrayList<>();
        for (int i = 0; i < n; i++) roads.add(new ArrayList<>());
        for (int[] e : edges) {
            roads.get(e[0]).add(new int[]{e[1], e[2]});
            roads.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[] fastest = new int[n];
        Arrays.fill(fastest, Integer.MAX_VALUE);
        PriorityQueue<int[]> queue = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        queue.add(new int[]{passingFees[0], 0, 0});
        while (!queue.isEmpty()) {
            int[] s = queue.poll();
            int cost = s[0], time = s[1], city = s[2];
            if (city == n - 1) return cost;
            if (time >= fastest[city]) continue;
            fastest[city] = time;
            for (int[] r : roads.get(city)) {
                int arrival = time + r[1];
                if (arrival <= maxTime && arrival < fastest[r[0]]) queue.add(new int[]{cost + passingFees[r[0]], arrival, r[0]});
            }
        }
        return -1;
    }
}
