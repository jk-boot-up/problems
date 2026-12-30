package com.jk.explore.problems.leetcode.p3067.v2;

import java.util.ArrayList;
import java.util.List;

public class ConnectableServers {

    private final List<List<int[]>> graph = new ArrayList<>();
    private int speed;

    public int[] countPairsOfConnectableServers(int[][] edges, int signalSpeed) {
        int n = edges.length + 1;
        speed = signalSpeed;
        graph.clear();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[] count = new int[n];
        for (int c = 0; c < n; c++) {
            int before = 0;
            for (int[] e : graph.get(c)) {
                int branch = fitting(e[0], c, e[1]);
                count[c] += before * branch;
                before += branch;
            }
        }
        return count;
    }

    private int fitting(int node, int parent, int distance) {
        int found = distance % speed == 0 ? 1 : 0;
        for (int[] e : graph.get(node)) if (e[0] != parent) found += fitting(e[0], node, distance + e[1]);
        return found;
    }
}
