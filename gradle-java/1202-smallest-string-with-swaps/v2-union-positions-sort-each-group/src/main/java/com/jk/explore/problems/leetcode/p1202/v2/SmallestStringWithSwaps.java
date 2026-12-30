package com.jk.explore.problems.leetcode.p1202.v2;

import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;

public class SmallestStringWithSwaps {

    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (List<Integer> p : pairs) parent[find(parent, p.get(0))] = find(parent, p.get(1));
        List<PriorityQueue<Character>> letters = new ArrayList<>();
        for (int i = 0; i < n; i++) letters.add(null);
        for (int i = 0; i < n; i++) {
            int g = find(parent, i);
            if (letters.get(g) == null) letters.set(g, new PriorityQueue<>());
            letters.get(g).add(s.charAt(i));
        }
        StringBuilder out = new StringBuilder(n);
        for (int i = 0; i < n; i++) out.append(letters.get(find(parent, i)).poll());
        return out.toString();
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
