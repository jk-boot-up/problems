package com.jk.explore.problems.leetcode.p2942.v2;

import java.util.ArrayList;
import java.util.List;

public class WordsContaining {

    public List<Integer> findWordsContaining(String[] words, char x) {
        List<Integer> found = new ArrayList<>();
        for (int i = 0; i < words.length; i++) if (words[i].indexOf(x) >= 0) found.add(i);
        return found;
    }
}
