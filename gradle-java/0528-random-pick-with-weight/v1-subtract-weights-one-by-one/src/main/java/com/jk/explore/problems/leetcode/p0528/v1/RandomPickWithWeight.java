package com.jk.explore.problems.leetcode.p0528.v1;

import java.util.Random;

public class RandomPickWithWeight {

    private final int[] w;
    private final Random random;
    private final int total;

    public RandomPickWithWeight(int[] w) {
        this(w, new Random());
    }

    RandomPickWithWeight(int[] w, Random random) {
        this.w = w;
        this.random = random;
        int sum = 0;
        for (int x : w) sum += x;
        total = sum;
    }

    public int pickIndex() {
        int r = random.nextInt(total), i = 0;
        while (r >= w[i]) r -= w[i++];
        return i;
    }
}
