package com.jk.explore.problems.leetcode.p0381.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class RandomizedCollection {

    private final List<Integer> values = new ArrayList<>();
    private final Random random = new Random();

    public RandomizedCollection() {
    }

    public boolean insert(int val) {
        boolean isNew = !values.contains(val);
        values.add(val);
        return isNew;
    }

    public boolean remove(int val) {
        return values.remove((Integer) val);
    }

    public int getRandom() {
        return values.get(random.nextInt(values.size()));
    }
}
