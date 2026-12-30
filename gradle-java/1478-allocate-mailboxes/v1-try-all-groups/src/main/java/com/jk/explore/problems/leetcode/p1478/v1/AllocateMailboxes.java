package com.jk.explore.problems.leetcode.p1478.v1;

import java.util.Arrays;

public class AllocateMailboxes {

    public int minDistance(int[] houses, int k) {
        int[] h = houses.clone();
        Arrays.sort(h);
        return serve(h, 0, k);
    }

    private int serve(int[] h, int from, int k) {
        if (from == h.length) return 0;
        if (k == 0) return Integer.MAX_VALUE;
        int best = Integer.MAX_VALUE;
        for (int to = from; to < h.length; to++) {
            int rest = serve(h, to + 1, k - 1);
            if (rest == Integer.MAX_VALUE) continue;
            int median = h[(from + to) >>> 1];
            for (int i = from; i <= to; i++) rest += Math.abs(h[i] - median);
            best = Math.min(best, rest);
        }
        return best;
    }
}
