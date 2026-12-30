package com.jk.explore.problems.leetcode.p2034.v1;

import java.util.PriorityQueue;

public class StockPrice {

    private final MyHashMap<Integer, Integer> priceAt = new MyHashMap<>();
    private final PriorityQueue<int[]> highest = new PriorityQueue<>((a, b) -> Integer.compare(b[1], a[1]));
    private final PriorityQueue<int[]> lowest = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
    private int latest;

    public StockPrice() {
    }

    public void update(int timestamp, int price) {
        priceAt.put(timestamp, price);
        int[] record = {timestamp, price};
        highest.add(record);
        lowest.add(record);
        latest = Math.max(latest, timestamp);
    }

    public int current() {
        return priceAt.get(latest);
    }

    public int maximum() {
        return top(highest);
    }

    public int minimum() {
        return top(lowest);
    }

    private int top(PriorityQueue<int[]> heap) {
        while (priceAt.get(heap.peek()[0]) != heap.peek()[1]) heap.poll();
        return heap.peek()[1];
    }
}
