package com.jk.explore.problems.leetcode.p3607.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class PowerGridMaintenance {

    public int[] processQueries(int c, int[][] connections, int[][] queries) {
        List<List<Integer>> near = new ArrayList<>();
        for (int i = 0; i <= c; i++) near.add(new ArrayList<>());
        for (int[] e : connections) {
            near.get(e[0]).add(e[1]);
            near.get(e[1]).add(e[0]);
        }
        boolean[] offline = new boolean[c + 1];
        List<Integer> answers = new ArrayList<>();
        for (int[] q : queries) {
            if (q[0] == 2) offline[q[1]] = true;
            else answers.add(offline[q[1]] ? smallest(near, offline, q[1]) : q[1]);
        }
        return answers.stream().mapToInt(Integer::intValue).toArray();
    }

    private int smallest(List<List<Integer>> near, boolean[] offline, int start) {
        boolean[] seen = new boolean[offline.length];
        Deque<Integer> queue = new ArrayDeque<>(List.of(start));
        seen[start] = true;
        int best = -1;
        while (!queue.isEmpty()) {
            int x = queue.poll();
            if (!offline[x] && (best < 0 || x < best)) best = x;
            for (int y : near.get(x)) {
                if (seen[y]) continue;
                seen[y] = true;
                queue.add(y);
            }
        }
        return best;
    }
}
