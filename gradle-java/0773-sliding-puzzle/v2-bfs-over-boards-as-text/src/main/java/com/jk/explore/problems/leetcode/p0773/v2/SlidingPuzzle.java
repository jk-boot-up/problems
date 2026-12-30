package com.jk.explore.problems.leetcode.p0773.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class SlidingPuzzle {

    public int slidingPuzzle(int[][] board) {
        int[][] next = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};
        StringBuilder text = new StringBuilder();
        for (int[] row : board) for (int x : row) text.append(x);
        String start = text.toString();
        MyHashSet<String> seen = new MyHashSet<>();
        seen.add(start);
        Deque<String> queue = new ArrayDeque<>(List.of(start));
        for (int moves = 0; !queue.isEmpty(); moves++) {
            for (int left = queue.size(); left > 0; left--) {
                String s = queue.poll();
                if (s.equals("123450")) return moves;
                int zero = s.indexOf('0');
                for (int to : next[zero]) {
                    char[] a = s.toCharArray();
                    a[zero] = a[to];
                    a[to] = '0';
                    String t = new String(a);
                    if (seen.contains(t)) continue;
                    seen.add(t);
                    queue.add(t);
                }
            }
        }
        return -1;
    }
}
