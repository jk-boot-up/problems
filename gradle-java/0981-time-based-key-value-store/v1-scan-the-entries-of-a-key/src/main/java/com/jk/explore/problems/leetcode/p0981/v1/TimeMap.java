package com.jk.explore.problems.leetcode.p0981.v1;

import java.util.ArrayList;
import java.util.List;

public class TimeMap {

    private record Entry(int timestamp, String value) { }

    private final MyHashMap<String, List<Entry>> entries = new MyHashMap<>();

    public void set(String key, String value, int timestamp) {
        entries.computeIfAbsent(key, k -> new ArrayList<>()).add(new Entry(timestamp, value));
    }

    public String get(String key, int timestamp) {
        List<Entry> list = entries.getOrDefault(key, List.of());
        for (int i = list.size() - 1; i >= 0; i--) if (list.get(i).timestamp() <= timestamp) return list.get(i).value();
        return "";
    }
}
