package com.jk.explore.problems.leetcode.p1967.v2;

import java.util.ArrayList;
import java.util.List;

public class CountPatternsInWord {

    public int numOfStrings(String[] patterns, String word) {
        List<int[]> next = new ArrayList<>(List.of(new int[26]));
        int[] end = new int[patterns.length];
        for (int p = 0; p < patterns.length; p++) {
            int node = 0;
            for (char c : patterns[p].toCharArray()) {
                if (next.get(node)[c - 'a'] == 0) {
                    next.get(node)[c - 'a'] = next.size();
                    next.add(new int[26]);
                }
                node = next.get(node)[c - 'a'];
            }
            end[p] = node;
        }
        int[] fail = new int[next.size()];
        List<Integer> order = new ArrayList<>(List.of(0));
        for (int i = 0; i < order.size(); i++) {
            int node = order.get(i);
            for (int c = 0; c < 26; c++) {
                int child = next.get(node)[c], shortcut = node == 0 ? 0 : next.get(fail[node])[c];
                if (child == 0) next.get(node)[c] = shortcut;
                else {
                    fail[child] = shortcut;
                    order.add(child);
                }
            }
        }
        boolean[] reached = new boolean[next.size()];
        int state = 0;
        for (char c : word.toCharArray()) {
            state = next.get(state)[c - 'a'];
            reached[state] = true;
        }
        for (int i = order.size() - 1; i > 0; i--) if (reached[order.get(i)]) reached[fail[order.get(i)]] = true;
        int count = 0;
        for (int e : end) if (reached[e]) count++;
        return count;
    }
}
