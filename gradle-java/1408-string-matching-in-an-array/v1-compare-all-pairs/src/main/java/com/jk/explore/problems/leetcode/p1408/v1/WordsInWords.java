package com.jk.explore.problems.leetcode.p1408.v1;

import java.util.ArrayList;
import java.util.List;

public class WordsInWords {

    public List<String> stringMatching(String[] words) {
        List<String> out = new ArrayList<>();
        for (String word : words) {
            for (String other : words) {
                if (word == other || !other.contains(word)) continue;
                out.add(word);
                break;
            }
        }
        return out;
    }
}
