package com.jk.explore.problems.leetcode.p0432.v1;

import java.util.*;

public class AllOne {

    private final MyHashMap<String, Integer> count = new MyHashMap<>();

    public AllOne() {
    }

    public void inc(String key) {
        count.merge(key, 1, Integer::sum);
    }

    public void dec(String key) {
        if (count.merge(key, -1, Integer::sum) == 0) count.remove(key);
    }

    public String getMaxKey() {
        String best = "";
        for (String k : count.keys()) if (best.isEmpty() || count.get(k) > count.get(best)) best = k;
        return best;
    }

    public String getMinKey() {
        String best = "";
        for (String k : count.keys()) if (best.isEmpty() || count.get(k) < count.get(best)) best = k;
        return best;
    }
}
