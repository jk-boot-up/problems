package com.jk.explore.problems.leetcode.p0834.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class SumOfDistances {

    public int[] sumOfDistancesInTree(int n, int[][] edges) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) {
            next.get(e[0]).add(e[1]);
            next.get(e[1]).add(e[0]);
        }
        int[] parent = new int[n], order = new int[n], size = new int[n], answer = new int[n];
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; i++) {
            for (int child : next.get(order[i])) {
                if (child == parent[order[i]]) continue;
                parent[child] = order[i];
                order[found++] = child;
            }
        }
        Arrays.fill(size, 1);
        for (int i = n - 1; i > 0; i--) {
            size[parent[order[i]]] += size[order[i]];
            answer[0] += size[order[i]]; // each node of this subtree uses the edge to the parent
        }
        for (int i = 1; i < n; i++) answer[order[i]] = answer[parent[order[i]]] + n - 2 * size[order[i]];
        return answer;
    }
}
