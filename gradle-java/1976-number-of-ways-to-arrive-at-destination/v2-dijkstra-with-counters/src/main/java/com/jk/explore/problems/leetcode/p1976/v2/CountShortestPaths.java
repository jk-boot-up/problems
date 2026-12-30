package com.jk.explore.problems.leetcode.p1976.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.PriorityQueue;

public class CountShortestPaths {

    public int countPaths(int n, int[][] roads) {
        List<List<int[]>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] r : roads) {
            next.get(r[0]).add(new int[]{r[1], r[2]});
            next.get(r[1]).add(new int[]{r[0], r[2]});
        }
        long[] time = new long[n];
        int[] ways = new int[n];
        Arrays.fill(time, Long.MAX_VALUE);
        time[0] = 0;
        ways[0] = 1;
        PriorityQueue<long[]> queue = new PriorityQueue<>(Comparator.comparingLong(a -> a[0]));
        queue.add(new long[]{0, 0});
        while (!queue.isEmpty()) {
            long[] p = queue.poll();
            int node = (int) p[1];
            if (p[0] > time[node]) continue;
            for (int[] e : next.get(node)) {
                long t = p[0] + e[1];
                if (t < time[e[0]]) {
                    time[e[0]] = t;
                    ways[e[0]] = ways[node];
                    queue.add(new long[]{t, e[0]});
                } else if (t == time[e[0]]) ways[e[0]] = (ways[e[0]] + ways[node]) % 1_000_000_007;
            }
        }
        return ways[n - 1];
    }
}
