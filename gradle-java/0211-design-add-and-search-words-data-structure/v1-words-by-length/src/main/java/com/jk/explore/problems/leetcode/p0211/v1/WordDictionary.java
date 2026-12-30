package com.jk.explore.problems.leetcode.p0211.v1;

import java.util.ArrayList;
import java.util.List;

public class WordDictionary {

    private final MyHashMap<Integer, List<String>> byLength = new MyHashMap<>();

    public void addWord(String word) {
        byLength.computeIfAbsent(word.length(), length -> new ArrayList<>()).add(word);
    }

    public boolean search(String word) {
        for (String candidate : byLength.getOrDefault(word.length(), List.of())) if (matches(word, candidate)) return true;
        return false;
    }

    private boolean matches(String pattern, String word) {
        for (int i = 0; i < word.length(); i++)
            if (pattern.charAt(i) != '.' && pattern.charAt(i) != word.charAt(i)) return false;
        return true;
    }
}
