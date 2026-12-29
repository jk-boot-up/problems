package com.jk.explore.problems.leetcode.p1160.v2;

import java.util.*;

public class WordsFromCharacters {

    public int countCharacters(String[] words, String chars) {
        int[] supply = new int[26];
        for (char c : chars.toCharArray()) supply[c - 'a']++;
        int total = 0;
        for (String word : words) {
            int[] used = new int[26];
            boolean good = true;
            for (char c : word.toCharArray()) good &= ++used[c - 'a'] <= supply[c - 'a'];
            if (good) total += word.length();
        }
        return total;
    }
}
