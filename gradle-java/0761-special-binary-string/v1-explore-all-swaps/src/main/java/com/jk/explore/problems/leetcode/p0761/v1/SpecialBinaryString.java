package com.jk.explore.problems.leetcode.p0761.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class SpecialBinaryString {

    public String makeLargestSpecial(String s) {
        MyHashSet<String> seen = new MyHashSet<>();
        Deque<String> todo = new ArrayDeque<>(List.of(s));
        seen.add(s);
        String best = s;
        while (!todo.isEmpty()) {
            String t = todo.poll();
            if (t.compareTo(best) > 0) best = t;
            for (int i = 0; i < t.length(); i++) {
                for (int j = i + 2; j < t.length(); j += 2) {
                    if (!special(t, i, j)) continue;
                    for (int k = j + 2; k <= t.length(); k += 2) {
                        if (!special(t, j, k)) continue;
                        String next = t.substring(0, i) + t.substring(j, k) + t.substring(i, j) + t.substring(k);
                        if (seen.add(next)) todo.add(next);
                    }
                }
            }
        }
        return best;
    }

    private boolean special(String t, int from, int to) {
        int open = 0;
        for (int i = from; i < to; i++) {
            open += t.charAt(i) == '1' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
}
