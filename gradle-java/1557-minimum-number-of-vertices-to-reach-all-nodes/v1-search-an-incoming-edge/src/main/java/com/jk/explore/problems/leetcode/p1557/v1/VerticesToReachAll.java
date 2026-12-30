package com.jk.explore.problems.leetcode.p1557.v1;

import java.util.ArrayList;
import java.util.List;

public class VerticesToReachAll {

    public List<Integer> findSmallestSetOfVertices(int n, List<List<Integer>> edges) {
        List<Integer> out = new ArrayList<>();
        for (int v = 0; v < n; v++) {
            boolean reached = false;
            for (List<Integer> e : edges) {
                if (e.get(1) != v) continue;
                reached = true;
                break;
            }
            if (!reached) out.add(v);
        }
        return out;
    }
}
