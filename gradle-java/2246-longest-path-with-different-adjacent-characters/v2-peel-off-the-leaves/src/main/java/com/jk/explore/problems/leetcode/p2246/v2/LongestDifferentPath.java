package com.jk.explore.problems.leetcode.p2246.v2;

import java.util.Arrays;

public class LongestDifferentPath {

    public int longestPath(int[] parent, String s) {
        int n = parent.length, best = 1;
        int[] open = new int[n], chain = new int[n];
        for (int i = 1; i < n; i++) open[parent[i]]++;
        Arrays.fill(chain, 1);
        for (int leaf = 0; leaf < n; leaf++) {
            if (open[leaf] != 0) continue;
            for (int u = leaf; u > 0; u = parent[u]) {
                int p = parent[u];
                open[u] = -1; // done
                if (s.charAt(u) != s.charAt(p)) {
                    best = Math.max(best, chain[p] + chain[u]);
                    chain[p] = Math.max(chain[p], chain[u] + 1);
                }
                if (--open[p] > 0) break;
            }
        }
        return best;
    }
}
