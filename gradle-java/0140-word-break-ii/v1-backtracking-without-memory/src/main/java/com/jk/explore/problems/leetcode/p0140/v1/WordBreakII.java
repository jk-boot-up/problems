package com.jk.explore.problems.leetcode.p0140.v1;

import java.util.ArrayList;
import java.util.List;

public class WordBreakII {

    public List<String> wordBreak(String s, List<String> wordDict) {
        MyHashSet<String> words = new MyHashSet<>();
        for (String word : wordDict) words.add(word);
        List<String> out = new ArrayList<>();
        split(s, 0, words, new ArrayList<>(), out);
        return out;
    }

    private void split(String s, int from, MyHashSet<String> words, List<String> sentence, List<String> out) {
        if (from == s.length()) {
            out.add(String.join(" ", sentence));
            return;
        }
        for (int to = from + 1; to <= s.length(); to++) {
            String word = s.substring(from, to);
            if (!words.contains(word)) continue;
            sentence.add(word);
            split(s, to, words, sentence, out);
            sentence.removeLast();
        }
    }
}
