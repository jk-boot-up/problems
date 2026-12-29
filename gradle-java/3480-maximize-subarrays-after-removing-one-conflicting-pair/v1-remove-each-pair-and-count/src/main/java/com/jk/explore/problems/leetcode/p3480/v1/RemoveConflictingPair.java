package com.jk.explore.problems.leetcode.p3480.v1;

import java.util.*;

public class RemoveConflictingPair {

    public long maxSubarrays(int n, int[][] conflictingPairs) {
        long best = 0;
        for (int[] removed : conflictingPairs) {
            int[] limit = new int[n + 1];
            for (int[] p : conflictingPairs) {
                if (p == removed) continue;
                int b = Math.max(p[0], p[1]);
                limit[b] = Math.max(limit[b], Math.min(p[0], p[1]));
            }
            long count = 0;
            for (int r = 1; r <= n; r++) {
                limit[r] = Math.max(limit[r], limit[r - 1]);
                count += r - limit[r];
            }
            best = Math.max(best, count);
        }
        return best;
    }
}
