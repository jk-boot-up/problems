package com.jk.explore.problems.leetcode.p3076.v2;

import java.util.*;

public class UncommonSubstring {

    public String[] shortestSubstrings(String[] arr) {
        MyHashMap<String, Integer> words = new MyHashMap<>();
        for (String word : arr) {
            MyHashSet<String> own = new MyHashSet<>();
            for (int i = 0; i < word.length(); i++)
                for (int j = i + 1; j <= word.length(); j++)
                    if (own.add(word.substring(i, j))) words.merge(word.substring(i, j), 1, Integer::sum);
        }
        String[] out = new String[arr.length];
        for (int w = 0; w < arr.length; w++) out[w] = shortest(arr[w], words);
        return out;
    }

    private String shortest(String word, MyHashMap<String, Integer> words) {
        for (int length = 1; length <= word.length(); length++) {
            String best = "";
            for (int i = 0; i + length <= word.length(); i++) {
                String part = word.substring(i, i + length);
                if (words.get(part) == 1 && (best.isEmpty() || part.compareTo(best) < 0)) best = part;
            }
            if (!best.isEmpty()) return best;
        }
        return "";
    }
}
