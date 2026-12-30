package com.jk.explore.problems.leetcode.p3607.v2;

import java.util.ArrayList;
import java.util.List;

public class PowerGridMaintenance {

    public int[] processQueries(int c, int[][] connections, int[][] queries) {
        int[] parent = new int[c + 1], next = new int[c + 1];
        List<List<Integer>> members = new ArrayList<>();
        for (int i = 0; i <= c; i++) {
            parent[i] = i;
            members.add(new ArrayList<>());
        }
        for (int[] e : connections) parent[find(parent, e[0])] = find(parent, e[1]);
        for (int i = 1; i <= c; i++) members.get(find(parent, i)).add(i);
        boolean[] offline = new boolean[c + 1];
        List<Integer> answers = new ArrayList<>();
        for (int[] q : queries) {
            int x = q[1];
            if (q[0] == 2) offline[x] = true;
            else if (!offline[x]) answers.add(x);
            else {
                int grid = find(parent, x);
                List<Integer> list = members.get(grid);
                while (next[grid] < list.size() && offline[list.get(next[grid])]) next[grid]++;
                answers.add(next[grid] < list.size() ? list.get(next[grid]) : -1);
            }
        }
        return answers.stream().mapToInt(Integer::intValue).toArray();
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
