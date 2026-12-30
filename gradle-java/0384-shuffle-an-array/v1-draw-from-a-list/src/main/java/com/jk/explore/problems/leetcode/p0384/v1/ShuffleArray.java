package com.jk.explore.problems.leetcode.p0384.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class ShuffleArray {

    private final int[] original;
    private final Random rnd;

    public ShuffleArray(int[] nums) {
        this(nums, new Random());
    }

    ShuffleArray(int[] nums, Random rnd) {
        original = nums.clone();
        this.rnd = rnd;
    }

    public int[] reset() {
        return original.clone();
    }

    public int[] shuffle() {
        List<Integer> rest = new ArrayList<>();
        for (int x : original) rest.add(x);
        int[] out = new int[original.length];
        for (int i = 0; i < out.length; i++) out[i] = rest.remove(rnd.nextInt(rest.size()));
        return out;
    }
}
