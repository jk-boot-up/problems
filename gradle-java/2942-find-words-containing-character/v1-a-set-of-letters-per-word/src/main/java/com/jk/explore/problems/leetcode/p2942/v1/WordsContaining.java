package com.jk.explore.problems.leetcode.p2942.v1;

import java.util.ArrayList;
import java.util.List;

public class WordsContaining {

    public List<Integer> findWordsContaining(String[] words, char x) {
        List<Integer> found = new ArrayList<>();
        for (int i = 0; i < words.length; i++) {
            int letters = 0;
            for (char c : words[i].toCharArray()) letters |= 1 << c - 'a';
            if ((letters >> x - 'a' & 1) == 1) found.add(i);
        }
        return found;
    }
}
