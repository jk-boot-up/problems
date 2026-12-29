package com.jk.explore.problems.leetcode.p3330.v1;

import java.util.*;

public class PossibleOriginals {

    public int possibleStringCount(String word) {
        MyHashSet<String> texts = new MyHashSet<>();
        texts.add(word);
        for (int from = 0; from < word.length(); from++) {
            if (from > 0 && word.charAt(from) == word.charAt(from - 1)) continue; // not the start of a group
            for (int to = from + 1; to < word.length() && word.charAt(to) == word.charAt(from); to++)
                texts.add(word.substring(0, from) + word.substring(to));
        }
        return texts.size();
    }
}
