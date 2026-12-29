package com.jk.explore.problems.leetcode.p1319.v2;

import java.util.*;

public class ConnectNetwork {

    public int makeConnected(int n, int[][] connections) {
        if (connections.length < n - 1) return -1;
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int parts = n;
        for (int[] c : connections) {
            int a = find(parent, c[0]), b = find(parent, c[1]);
            if (a == b) continue;
            parent[a] = b;
            parts--;
        }
        return parts - 1;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
