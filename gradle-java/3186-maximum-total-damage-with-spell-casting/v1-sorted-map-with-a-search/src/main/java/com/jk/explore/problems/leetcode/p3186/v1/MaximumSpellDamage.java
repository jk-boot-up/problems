package com.jk.explore.problems.leetcode.p3186.v1;

import java.util.Map;
import java.util.TreeMap;

public class MaximumSpellDamage {

    public long maximumTotalDamage(int[] power) {
        TreeMap<Integer, Long> sum = new TreeMap<>(), best = new TreeMap<>();
        for (int p : power) sum.merge(p, (long) p, Long::sum);
        long result = 0;
        for (int d : sum.keySet()) {
            Map.Entry<Integer, Long> before = best.floorEntry(d - 3);
            result = Math.max(result, sum.get(d) + (before == null ? 0 : before.getValue()));
            best.put(d, result);
        }
        return result;
    }
}
