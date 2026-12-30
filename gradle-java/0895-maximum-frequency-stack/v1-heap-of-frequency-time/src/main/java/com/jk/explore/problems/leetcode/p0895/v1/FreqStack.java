package com.jk.explore.problems.leetcode.p0895.v1;

import java.util.PriorityQueue;

public class FreqStack {

    private final MyHashMap<Integer, Integer> count = new MyHashMap<>();
    private final PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(b[1], a[1]));
    private int time;

    public FreqStack() {
    }

    public void push(int val) {
        heap.add(new int[]{count.merge(val, 1, Integer::sum), time++, val});
    }

    public int pop() {
        int val = heap.poll()[2];
        count.merge(val, -1, Integer::sum);
        return val;
    }
}
