package com.jk.explore.problems.leetcode.p0380.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class RandomizedSet {

    private final List<Integer> values = new ArrayList<>();
    private final Random random;

    public RandomizedSet() {
        this(new Random());
    }

    RandomizedSet(Random random) {
        this.random = random;
    }

    public boolean insert(int val) {
        return !values.contains(val) && values.add(val);
    }

    public boolean remove(int val) {
        return values.remove(Integer.valueOf(val));
    }

    public int getRandom() {
        return values.get(random.nextInt(values.size()));
    }
}
