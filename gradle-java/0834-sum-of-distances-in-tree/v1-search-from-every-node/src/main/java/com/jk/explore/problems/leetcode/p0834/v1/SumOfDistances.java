package com.jk.explore.problems.leetcode.p0834.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class SumOfDistances {

    public int[] sumOfDistancesInTree(int n, int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] answer = new int[n];
        for (int start = 0; start < n; start++) {
            int[] distance = new int[n];
            Arrays.fill(distance, -1);
            distance[start] = 0;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            while (!queue.isEmpty()) {
                int node = queue.poll();
                answer[start] += distance[node];
                for (int to : next.get(node)) {
                    if (distance[to] >= 0) continue;
                    distance[to] = distance[node] + 1;
                    queue.add(to);
                }
            }
        }
        return answer;
    }
}
