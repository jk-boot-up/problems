package com.jk.explore.problems.leetcode.p2493.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class MaximumGroups {

    public int magnificentSets(int n, int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i <= n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] best = new int[n + 1]; // by smallest node of the component
        for (int start = 1; start <= n; start++) {
            int[] level = new int[n + 1];
            level[start] = 1;
            int smallest = start, last = 1;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            while (!queue.isEmpty()) {
                int node = queue.poll();
                smallest = Math.min(smallest, node);
                last = level[node];
                for (int to : next.get(node)) {
                    if (level[to] == level[node]) return -1;
                    if (level[to] > 0) continue;
                    level[to] = level[node] + 1;
                    queue.add(to);
                }
            }
            best[smallest] = Math.max(best[smallest], last);
        }
        return Arrays.stream(best).sum();
    }
}
