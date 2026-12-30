package com.jk.explore.problems.leetcode.p0939.v1;

import java.util.Arrays;

public class MinimumAreaRectangle {

    public int minAreaRect(int[][] points) {
        int[][] p = points.clone();
        Arrays.sort(p, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        MyHashMap<Long, Integer> last = new MyHashMap<>();
        int best = Integer.MAX_VALUE;
        for (int j = 0; j < p.length; j++) {
            for (int i = j - 1; i >= 0 && p[i][0] == p[j][0]; i--) {
                long pair = p[i][1] * 100_000L + p[j][1];
                Integer before = last.put(pair, p[j][0]);
                if (before != null) best = Math.min(best, (p[j][0] - before) * (p[j][1] - p[i][1]));
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }
}
