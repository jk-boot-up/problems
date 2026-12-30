package com.jk.explore.problems.leetcode.p1192.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class CriticalConnections {

    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> c : connections) {
            adj.get(c.get(0)).add(c.get(1));
            adj.get(c.get(1)).add(c.get(0));
        }
        List<List<Integer>> critical = new ArrayList<>();
        for (List<Integer> c : connections) {
            boolean[] seen = new boolean[n];
            Deque<Integer> stack = new ArrayDeque<>(List.of(0));
            seen[0] = true;
            int reached = 1;
            while (!stack.isEmpty()) {
                int u = stack.pop();
                for (int v : adj.get(u)) {
                    boolean removed = u == c.get(0) && v == c.get(1) || u == c.get(1) && v == c.get(0);
                    if (removed || seen[v]) continue;
                    seen[v] = true;
                    reached++;
                    stack.push(v);
                }
            }
            if (reached < n) critical.add(c);
        }
        return critical;
    }
}
