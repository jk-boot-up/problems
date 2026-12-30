package com.jk.explore.problems.leetcode.p3108.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class MinimumCostWalk {

    public int[] minimumCost(int n, int[][] edges, int[][] query) {
        List<List<int[]>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(new int[]{e[1], e[2]});
            next.get(e[1]).add(new int[]{e[0], e[2]});
        }
        int[] label = new int[n];
        Arrays.fill(label, -1);
        List<Integer> cost = new ArrayList<>();
        for (int start = 0; start < n; start++) {
            if (label[start] >= 0) continue;
            int id = cost.size(), all = -1;
            label[start] = id;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            while (!queue.isEmpty()) {
                for (int[] e : next.get(queue.poll())) {
                    all &= e[1];
                    if (label[e[0]] >= 0) continue;
                    label[e[0]] = id;
                    queue.add(e[0]);
                }
            }
            cost.add(all);
        }
        int[] out = new int[query.length];
        for (int i = 0; i < out.length; i++)
            out[i] = label[query[i][0]] == label[query[i][1]] ? cost.get(label[query[i][0]]) : -1;
        return out;
    }
}
