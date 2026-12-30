package com.jk.explore.problems.leetcode.p3480.v2;

import java.util.ArrayList;
import java.util.List;

public class RemoveConflictingPair {

    public long maxSubarrays(int n, int[][] conflictingPairs) {
        List<List<Integer>> partners = new ArrayList<>();
        for (int i = 0; i <= n; i++) partners.add(new ArrayList<>());
        for (int[] p : conflictingPairs) partners.get(Math.max(p[0], p[1])).add(Math.min(p[0], p[1]));
        long total = 0, bestGain = 0;
        long[] gain = new long[n + 1];
        int first = 0, second = 0;
        for (int r = 1; r <= n; r++) {
            for (int a : partners.get(r)) {
                if (a > first) {
                    second = first;
                    first = a;
                } else second = Math.max(second, a);
            }
            total += r - first;
            gain[first] += first - second;
            bestGain = Math.max(bestGain, gain[first]);
        }
        return total + bestGain;
    }
}
