package com.jk.explore.problems.leetcode.p0692.v1;

import java.util.ArrayList;
import java.util.List;

public class TopKFrequentWords {

    public List<String> topKFrequent(String[] words, int k) {
        MyHashMap<String, Integer> count = new MyHashMap<>();
        for (String word : words) count.merge(word, 1, Integer::sum);
        List<String> unique = new ArrayList<>();
        for (String word : count.keys()) unique.add(word);
        unique.sort((a, b) -> {
            int byCount = count.get(b) - count.get(a);
            return byCount != 0 ? byCount : a.compareTo(b);
        });
        return new ArrayList<>(unique.subList(0, k));
    }
}
