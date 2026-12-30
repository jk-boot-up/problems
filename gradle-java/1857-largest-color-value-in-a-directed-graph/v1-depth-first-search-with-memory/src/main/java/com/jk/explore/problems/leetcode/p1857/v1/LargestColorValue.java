package com.jk.explore.problems.leetcode.p1857.v1;

import java.util.ArrayList;
import java.util.List;

public class LargestColorValue {

    private List<List<Integer>> next;
    private int[][] count;
    private int[] state; // 0 new, 1 on the path, 2 finished

    public int largestPathValue(String colors, int[][] edges) {
        int n = colors.length(), best = 0;
        next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        for (int[] e : edges) next.get(e[0]).add(e[1]);
        count = new int[n][26];
        state = new int[n];
        for (int u = 0; u < n; u++) {
            if (!visit(u, colors)) return -1;
            for (int c : count[u]) best = Math.max(best, c);
        }
        return best;
    }

    private boolean visit(int u, String colors) {
        if (state[u] > 0) return state[u] == 2;
        state[u] = 1;
        for (int v : next.get(u)) {
            if (!visit(v, colors)) return false;
            for (int c = 0; c < 26; c++) count[u][c] = Math.max(count[u][c], count[v][c]);
        }
        count[u][colors.charAt(u) - 'a']++;
        state[u] = 2;
        return true;
    }
}
