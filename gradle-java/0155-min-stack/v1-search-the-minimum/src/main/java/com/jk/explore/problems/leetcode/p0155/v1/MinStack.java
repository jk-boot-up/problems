package com.jk.explore.problems.leetcode.p0155.v1;

import java.util.ArrayList;
import java.util.List;

public class MinStack {

    private final List<Integer> values = new ArrayList<>();

    public void push(int val) {
        values.add(val);
    }

    public void pop() {
        values.removeLast();
    }

    public int top() {
        return values.getLast();
    }

    public int getMin() {
        int min = values.getFirst();
        for (int v : values) min = Math.min(min, v);
        return min;
    }
}
