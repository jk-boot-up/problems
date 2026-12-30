package com.jk.explore.problems.leetcode.p0802.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class EventualSafeStates {

    public List<Integer> eventualSafeNodes(int[][] graph) {
        int n = graph.length;
        List<List<Integer>> before = new ArrayList<>();
        for (int i = 0; i < n; i++) before.add(new ArrayList<>());
        int[] open = new int[n];
        Deque<Integer> safe = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            open[i] = graph[i].length;
            for (int j : graph[i]) before.get(j).add(i);
            if (open[i] == 0) safe.add(i);
        }
        while (!safe.isEmpty()) for (int i : before.get(safe.poll())) if (--open[i] == 0) safe.add(i);
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < n; i++) if (open[i] == 0) out.add(i);
        return out;
    }
}
