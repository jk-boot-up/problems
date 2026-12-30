package com.jk.explore.problems.leetcode.p0488.v2;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;

public class ZumaGame {

    public int findMinStep(String board, String hand) {
        char[] h = hand.toCharArray();
        Arrays.sort(h);
        MyHashSet<String> seen = new MyHashSet<>();
        Deque<String[]> queue = new ArrayDeque<>();
        queue.add(new String[]{board, new String(h)});
        for (int steps = 1; !queue.isEmpty(); steps++) {
            for (int left = queue.size(); left > 0; left--) {
                String[] state = queue.poll();
                String b = state[0], balls = state[1];
                for (int k = 0; k < balls.length(); k++) {
                    char c = balls.charAt(k);
                    if (k > 0 && balls.charAt(k - 1) == c) continue;
                    String rest = balls.substring(0, k) + balls.substring(k + 1);
                    for (int i = 0; i < b.length(); i++) {
                        if (i > 0 && b.charAt(i - 1) == c) continue; // same as inserting before this group
                        boolean joins = b.charAt(i) == c, separates = i > 0 && b.charAt(i - 1) == b.charAt(i);
                        if (!joins && !separates) continue;
                        String next = collapse(b.substring(0, i) + c + b.substring(i));
                        if (next.isEmpty()) return steps;
                        if (!rest.isEmpty() && seen.add(next + " " + rest)) queue.add(new String[]{next, rest});
                    }
                }
            }
        }
        return -1;
    }

    private String collapse(String s) {
        for (int i = 0, j; i < s.length(); i = j) {
            for (j = i; j < s.length() && s.charAt(j) == s.charAt(i); ) j++;
            if (j - i >= 3) return collapse(s.substring(0, i) + s.substring(j));
        }
        return s;
    }
}
