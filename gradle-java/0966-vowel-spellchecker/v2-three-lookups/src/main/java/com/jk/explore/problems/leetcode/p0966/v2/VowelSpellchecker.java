package com.jk.explore.problems.leetcode.p0966.v2;

import java.util.*;

public class VowelSpellchecker {

    public String[] spellchecker(String[] wordlist, String[] queries) {
        MyHashSet<String> exact = new MyHashSet<>();
        MyHashMap<String, String> lower = new MyHashMap<>(), masked = new MyHashMap<>();
        for (String w : wordlist) {
            exact.add(w);
            lower.putIfAbsent(w.toLowerCase(), w);
            masked.putIfAbsent(mask(w), w);
        }
        String[] out = new String[queries.length];
        for (int i = 0; i < out.length; i++) {
            String q = queries[i];
            out[i] = exact.contains(q) ? q : lower.getOrDefault(q.toLowerCase(), masked.getOrDefault(mask(q), ""));
        }
        return out;
    }

    private String mask(String w) {
        return w.toLowerCase().replaceAll("[aeiou]", "*");
    }
}
