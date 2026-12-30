package com.jk.explore.problems.leetcode.p1202.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class SmallestStringWithSwaps {

    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> p : pairs) {
            adj.get(p.get(0)).add(p.get(1));
            adj.get(p.get(1)).add(p.get(0));
        }
        char[] out = new char[n];
        boolean[] seen = new boolean[n];
        for (int i = 0; i < n; i++) {
            if (seen[i]) continue;
            List<Integer> group = new ArrayList<>(List.of(i));
            seen[i] = true;
            for (int k = 0; k < group.size(); k++) {
                for (int j : adj.get(group.get(k))) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    group.add(j);
                }
            }
            List<Character> letters = new ArrayList<>();
            for (int j : group) letters.add(s.charAt(j));
            Collections.sort(group);
            Collections.sort(letters);
            for (int k = 0; k < group.size(); k++) out[group.get(k)] = letters.get(k);
        }
        return new String(out);
    }
}
