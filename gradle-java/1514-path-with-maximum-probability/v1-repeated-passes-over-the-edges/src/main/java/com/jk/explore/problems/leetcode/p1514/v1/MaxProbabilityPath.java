package com.jk.explore.problems.leetcode.p1514.v1;

import java.util.*;

public class MaxProbabilityPath {

    public double maxProbability(int n, int[][] edges, double[] succProb, int start, int end) {
        double[] best = new double[n];
        best[start] = 1;
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < edges.length; i++) {
                int a = edges[i][0], b = edges[i][1];
                if (best[a] * succProb[i] > best[b]) {
                    best[b] = best[a] * succProb[i];
                    changed = true;
                }
                if (best[b] * succProb[i] > best[a]) {
                    best[a] = best[b] * succProb[i];
                    changed = true;
                }
            }
        }
        return best[end];
    }
}
