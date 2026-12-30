package com.jk.explore.problems.leetcode.p2034.v2;

import java.util.TreeMap;

public class StockPrice {

    private final MyHashMap<Integer, Integer> priceAt = new MyHashMap<>();
    private final TreeMap<Integer, Integer> prices = new TreeMap<>();
    private int latest;

    public StockPrice() {
    }

    public void update(int timestamp, int price) {
        Integer old = priceAt.get(timestamp);
        if (old != null) prices.computeIfPresent(old, (k, n) -> n == 1 ? null : n - 1);
        priceAt.put(timestamp, price);
        prices.merge(price, 1, Integer::sum);
        latest = Math.max(latest, timestamp);
    }

    public int current() {
        return priceAt.get(latest);
    }

    public int maximum() {
        return prices.lastKey();
    }

    public int minimum() {
        return prices.firstKey();
    }
}
