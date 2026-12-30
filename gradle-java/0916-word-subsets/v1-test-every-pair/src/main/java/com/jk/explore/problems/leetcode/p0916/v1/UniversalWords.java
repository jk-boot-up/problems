package com.jk.explore.problems.leetcode.p0916.v1;

import java.util.ArrayList;
import java.util.List;

public class UniversalWords {

    public List<String> wordSubsets(String[] words1, String[] words2) {
        List<String> out = new ArrayList<>();
        for (String a : words1) {
            boolean universal = true;
            for (int i = 0; i < words2.length && universal; i++) universal = isSubset(words2[i], a);
            if (universal) out.add(a);
        }
        return out;
    }

    private boolean isSubset(String b, String a) {
        int[] count = new int[26];
        for (char c : a.toCharArray()) count[c - 'a']++;
        for (char c : b.toCharArray()) if (--count[c - 'a'] < 0) return false;
        return true;
    }
}
