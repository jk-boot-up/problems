package com.jk.explore.problems.leetcode.p1002.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class CommonCharacters {

    public List<String> commonChars(String[] words) {
        int[] common = new int[26];
        Arrays.fill(common, Integer.MAX_VALUE);
        for (String w : words) {
            int[] count = new int[26];
            for (char c : w.toCharArray()) count[c - 'a']++;
            for (int i = 0; i < 26; i++) common[i] = Math.min(common[i], count[i]);
        }
        List<String> out = new ArrayList<>();
        for (int i = 0; i < 26; i++)
            for (int k = 0; k < common[i]; k++) out.add(String.valueOf((char) ('a' + i)));
        return out;
    }
}
