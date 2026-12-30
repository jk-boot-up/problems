package com.jk.explore.problems.leetcode.p1319.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class ConnectNetwork {

    public int makeConnected(int n, int[][] connections) {
        if (connections.length < n - 1) return -1;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] c : connections) {
            adj.get(c[0]).add(c[1]);
            adj.get(c[1]).add(c[0]);
        }
        boolean[] seen = new boolean[n];
        int parts = 0;
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (seen[i]) continue;
            parts++;
            seen[i] = true;
            stack.push(i);
            while (!stack.isEmpty()) {
                for (int y : adj.get(stack.pop())) {
                    if (seen[y]) continue;
                    seen[y] = true;
                    stack.push(y);
                }
            }
        }
        return parts - 1;
    }
}
