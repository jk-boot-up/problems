package com.jk.explore.problems.leetcode.p0916.v2;

import java.util.ArrayList;
import java.util.List;

public class UniversalWords {

    public List<String> wordSubsets(String[] words1, String[] words2) {
        int[] needed = new int[26];
        for (String b : words2) {
            int[] count = count(b);
            for (int c = 0; c < 26; c++) needed[c] = Math.max(needed[c], count[c]);
        }
        List<String> out = new ArrayList<>();
        for (String a : words1) if (covers(count(a), needed)) out.add(a);
        return out;
    }

    private int[] count(String word) {
        int[] count = new int[26];
        for (char c : word.toCharArray()) count[c - 'a']++;
        return count;
    }

    private boolean covers(int[] count, int[] needed) {
        for (int c = 0; c < 26; c++) if (count[c] < needed[c]) return false;
        return true;
    }
}
