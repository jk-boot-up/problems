package com.jk.explore.problems.leetcode.p0528.v2;

import java.util.Random;

public class RandomPickWithWeight {

    private final int[] prefix;
    private final Random random;

    public RandomPickWithWeight(int[] w) {
        this(w, new Random());
    }

    RandomPickWithWeight(int[] w, Random random) {
        this.random = random;
        prefix = new int[w.length];
        int sum = 0;
        for (int i = 0; i < w.length; i++) prefix[i] = sum += w[i];
    }

    public int pickIndex() {
        int dart = random.nextInt(prefix[prefix.length - 1]) + 1, lo = 0, hi = prefix.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (prefix[mid] < dart) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
