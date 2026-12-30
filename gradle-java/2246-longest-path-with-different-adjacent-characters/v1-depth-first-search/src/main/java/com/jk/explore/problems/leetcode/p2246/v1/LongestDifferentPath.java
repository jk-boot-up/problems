package com.jk.explore.problems.leetcode.p2246.v1;

import java.util.ArrayList;
import java.util.List;

public class LongestDifferentPath {

    private List<List<Integer>> children;
    private int best;

    public int longestPath(int[] parent, String s) {
        children = new ArrayList<>();
        best = 0;
        for (int i = 0; i < parent.length; i++) children.add(new ArrayList<>());
        for (int i = 1; i < parent.length; i++) children.get(parent[i]).add(i);
        chain(0, s);
        return best;
    }

    private int chain(int u, String s) {
        int longest = 0, second = 0;
        for (int v : children.get(u)) {
            int length = chain(v, s);
            if (s.charAt(u) == s.charAt(v)) continue;
            if (length > longest) {
                second = longest;
                longest = length;
            } else second = Math.max(second, length);
        }
        best = Math.max(best, longest + second + 1);
        return longest + 1;
    }
}
