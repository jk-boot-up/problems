package com.jk.explore.problems.leetcode.p0381.v2;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class RandomizedCollection {

    private final List<Integer> values = new ArrayList<>();
    private final MyHashMap<Integer, MyHashSet<Integer>> positions = new MyHashMap<>();
    private final Random random = new Random();

    public RandomizedCollection() {
    }

    public boolean insert(int val) {
        MyHashSet<Integer> at = positions.computeIfAbsent(val, k -> new MyHashSet<>());
        at.add(values.size());
        values.add(val);
        return at.size() == 1;
    }

    public boolean remove(int val) {
        MyHashSet<Integer> at = positions.get(val);
        if (at == null || at.isEmpty()) return false;
        int hole = at.iterator().next(), end = values.size() - 1, last = values.get(end);
        at.remove(hole);
        if (hole != end) {
            values.set(hole, last);
            positions.get(last).remove(end);
            positions.get(last).add(hole);
        }
        values.removeLast();
        if (at.isEmpty()) positions.remove(val);
        return true;
    }

    public int getRandom() {
        return values.get(random.nextInt(values.size()));
    }
}
