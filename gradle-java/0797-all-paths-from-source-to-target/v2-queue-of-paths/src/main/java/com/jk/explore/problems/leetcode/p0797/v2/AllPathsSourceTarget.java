package com.jk.explore.problems.leetcode.p0797.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class AllPathsSourceTarget {

    public List<List<Integer>> allPathsSourceTarget(int[][] graph) {
        List<List<Integer>> out = new ArrayList<>();
        Deque<List<Integer>> queue = new ArrayDeque<>(List.of(List.of(0)));
        while (!queue.isEmpty()) {
            List<Integer> path = queue.poll();
            int last = path.get(path.size() - 1);
            if (last == graph.length - 1) out.add(path);
            for (int next : graph[last]) {
                List<Integer> longer = new ArrayList<>(path);
                longer.add(next);
                queue.add(longer);
            }
        }
        return out;
    }
}
