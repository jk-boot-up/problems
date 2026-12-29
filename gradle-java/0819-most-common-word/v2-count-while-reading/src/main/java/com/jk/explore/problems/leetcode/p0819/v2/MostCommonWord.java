package com.jk.explore.problems.leetcode.p0819.v2;

import java.util.*;

public class MostCommonWord {

    public String mostCommonWord(String paragraph, String[] banned) {
        MyHashSet<String> skip = new MyHashSet<>();
        for (String b : banned) skip.add(b);
        MyHashMap<String, Integer> count = new MyHashMap<>();
        StringBuilder word = new StringBuilder();
        String best = "";
        for (char c : (paragraph + ".").toCharArray()) {
            if (Character.isLetter(c)) {
                word.append(Character.toLowerCase(c));
                continue;
            }
            String w = word.toString();
            word.setLength(0);
            if (w.isEmpty() || skip.contains(w)) continue;
            if (count.merge(w, 1, Integer::sum) > count.getOrDefault(best, 0)) best = w;
        }
        return best;
    }
}
