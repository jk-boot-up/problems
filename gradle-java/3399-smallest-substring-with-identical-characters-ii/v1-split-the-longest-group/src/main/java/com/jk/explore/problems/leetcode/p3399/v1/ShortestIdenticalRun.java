package com.jk.explore.problems.leetcode.p3399.v1;

import java.util.PriorityQueue;

public class ShortestIdenticalRun {

    public int minLength(String s, int numOps) {
        int n = s.length(), odd = 0;
        for (int i = 0; i < n; i++) if ((s.charAt(i) - '0') != i % 2) odd++;
        if (Math.min(odd, n - odd) <= numOps) return 1;
        PriorityQueue<int[]> groups = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0])); // longest piece, group length, pieces
        for (int i = 1, from = 0; i <= n; i++) {
            if (i < n && s.charAt(i) == s.charAt(from)) continue;
            groups.add(new int[]{i - from, i - from, 1});
            from = i;
        }
        while (numOps-- > 0) {
            int[] g = groups.poll();
            g[2]++;
            g[0] = g[1] / g[2];
            groups.add(g);
        }
        return Math.max(2, groups.peek()[0]);
    }
}
