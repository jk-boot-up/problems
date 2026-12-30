package com.jk.explore.problems.leetcode.p1169.v2;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class InvalidTransactions {

    private record Entry(String line, int time, int amount, String city) {
    }

    public List<String> invalidTransactions(String[] transactions) {
        MyHashMap<String, List<Entry>> byName = new MyHashMap<>();
        for (String line : transactions) {
            String[] p = line.split(",");
            byName.computeIfAbsent(p[0], k -> new ArrayList<>()).add(new Entry(line, Integer.parseInt(p[1]), Integer.parseInt(p[2]), p[3]));
        }
        List<String> invalid = new ArrayList<>();
        for (List<Entry> list : byName.values()) {
            list.sort(Comparator.comparingInt(Entry::time));
            MyHashMap<String, Integer> cities = new MyHashMap<>();
            int from = 0, to = 0;
            for (Entry e : list) {
                while (to < list.size() && list.get(to).time() <= e.time() + 60) cities.merge(list.get(to++).city(), 1, Integer::sum);
                for (; list.get(from).time() < e.time() - 60; from++)
                    if (cities.merge(list.get(from).city(), -1, Integer::sum) == 0) cities.remove(list.get(from).city());
                if (e.amount() > 1000 || cities.size() > 1) invalid.add(e.line());
            }
        }
        return invalid;
    }
}
