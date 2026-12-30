package com.jk.explore.problems.leetcode.p1334.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;

public class CityWithFewestNeighbors {

    public int findTheCity(int n, int[][] edges, int distanceThreshold) {
        List<List<int[]>> roads = new ArrayList<>();
        for (int i = 0; i < n; i++) roads.add(new ArrayList<>());
        for (int[] e : edges) {
            roads.get(e[0]).add(new int[]{e[1], e[2]});
            roads.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int best = -1, fewest = n;
        for (int i = 0; i < n; i++) {
            int near = reachable(roads, i, distanceThreshold);
            if (near <= fewest) {
                fewest = near;
                best = i;
            }
        }
        return best;
    }

    private int reachable(List<List<int[]>> roads, int start, int limit) {
        boolean[] done = new boolean[roads.size()];
        PriorityQueue<int[]> queue = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        queue.add(new int[]{start, 0});
        int found = -1; // the start itself does not count
        while (!queue.isEmpty()) {
            int[] top = queue.poll();
            if (done[top[0]]) continue;
            done[top[0]] = true;
            found++;
            for (int[] road : roads.get(top[0])) if (!done[road[0]] && top[1] + road[1] <= limit) queue.add(new int[]{road[0], top[1] + road[1]});
        }
        return found;
    }
}
