package com.jk.explore.problems.leetcode.p3067.v1;

import java.util.ArrayList;
import java.util.List;

public class ConnectableServers {

    public int[] countPairsOfConnectableServers(int[][] edges, int signalSpeed) {
        int n = edges.length + 1;
        List<List<int[]>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(new int[]{e[1], e[2]});
            graph.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[][] d = new int[n][n];
        for (int i = 0; i < n; i++) measure(graph, i, -1, 0, d[i]);
        int[] count = new int[n];
        for (int c = 0; c < n; c++) {
            for (int a = 0; a < n; a++) {
                if (a == c || d[a][c] % signalSpeed != 0) continue;
                for (int b = a + 1; b < n; b++)
                    if (b != c && d[c][b] % signalSpeed == 0 && d[a][c] + d[c][b] == d[a][b]) count[c]++;
            }
        }
        return count;
    }

    private void measure(List<List<int[]>> graph, int node, int parent, int distance, int[] row) {
        row[node] = distance;
        for (int[] e : graph.get(node)) if (e[0] != parent) measure(graph, e[0], node, distance + e[1], row);
    }
}
