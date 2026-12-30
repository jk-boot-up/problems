package com.jk.explore.problems.leetcode.p1405.v1;

import java.util.PriorityQueue;

public class LongestHappyString {

    public String longestDiverseString(int a, int b, int c) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((x, y) -> Integer.compare(y[1], x[1]));
        int[] counts = {a, b, c};
        for (int i = 0; i < 3; i++) if (counts[i] > 0) heap.add(new int[]{'a' + i, counts[i]});
        StringBuilder out = new StringBuilder();
        while (!heap.isEmpty()) {
            int[] most = heap.poll();
            int n = out.length();
            if (n >= 2 && out.charAt(n - 1) == most[0] && out.charAt(n - 2) == most[0]) {
                if (heap.isEmpty()) break;
                int[] second = heap.poll();
                heap.add(most);
                most = second;
            }
            out.append((char) most[0]);
            if (--most[1] > 0) heap.add(most);
        }
        return out.toString();
    }
}
