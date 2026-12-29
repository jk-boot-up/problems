package com.jk.explore.problems.leetcode.p1160.v1;

import java.util.*;

public class WordsFromCharacters {

    public int countCharacters(String[] words, String chars) {
        int total = 0;
        for (String word : words) {
            StringBuilder left = new StringBuilder(chars);
            boolean good = true;
            for (int i = 0; i < word.length() && good; i++) {
                int at = left.indexOf(word.substring(i, i + 1));
                if (at < 0) good = false;
                else left.deleteCharAt(at);
            }
            if (good) total += word.length();
        }
        return total;
    }
}
