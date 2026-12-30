package com.jk.explore.problems.leetcode.p0895.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class FreqStack {

    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();
    private final List<Deque<Integer>> layers = new ArrayList<>();

    public FreqStack() {
    }

    public void push(int val) {
        int f = count.merge(val, 1, Integer::sum);
        if (f > layers.size()) layers.add(new ArrayDeque<>());
        layers.get(f - 1).push(val);
    }

    public int pop() {
        int val = layers.getLast().pop();
        if (layers.getLast().isEmpty()) layers.removeLast();
        count.merge(val, -1, Integer::sum);
        return val;
    }
}
