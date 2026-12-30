package com.jk.explore.problems.leetcode.p1743.v2;

import java.util.ArrayList;
import java.util.List;

public class RestoreArrayFromPairs {

    public int[] restoreArray(int[][] adjacentPairs) {
        MyHashMap<Integer, List<Integer>> next = new MyHashMap<>();
        for (int[] p : adjacentPairs) {
            next.computeIfAbsent(p[0], k -> new ArrayList<>(2)).add(p[1]);
            next.computeIfAbsent(p[1], k -> new ArrayList<>(2)).add(p[0]);
        }
        int[] out = new int[adjacentPairs.length + 1];
        for (int[] p : adjacentPairs) {
            if (next.get(p[0]).size() == 1) out[0] = p[0];
            if (next.get(p[1]).size() == 1) out[0] = p[1];
        }
        out[1] = next.get(out[0]).getFirst();
        for (int i = 2; i < out.length; i++) {
            List<Integer> both = next.get(out[i - 1]);
            out[i] = both.getFirst() == out[i - 2] ? both.getLast() : both.getFirst();
        }
        return out;
    }
}
