package com.jk.explore.problems.leetcode.p1557.v2;

import java.util.ArrayList;
import java.util.List;

public class VerticesToReachAll {

    public List<Integer> findSmallestSetOfVertices(int n, List<List<Integer>> edges) {
        boolean[] reached = new boolean[n];
        for (List<Integer> e : edges) reached[e.get(1)] = true;
        List<Integer> out = new ArrayList<>();
        for (int v = 0; v < n; v++) if (!reached[v]) out.add(v);
        return out;
    }
}
