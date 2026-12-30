package com.jk.explore.problems.leetcode.p0336.v2;

import java.util.ArrayList;
import java.util.List;

public class PalindromePairs {

    public List<List<Integer>> palindromePairs(String[] words) {
        MyHashMap<String, Integer> reversed = new MyHashMap<>();
        for (int i = 0; i < words.length; i++) reversed.put(new StringBuilder(words[i]).reverse().toString(), i);
        List<List<Integer>> out = new ArrayList<>();
        for (int i = 0; i < words.length; i++) {
            String w = words[i];
            for (int cut = 0; cut <= w.length(); cut++) {
                if (palindrome(w, 0, cut - 1)) {
                    Integer j = reversed.get(w.substring(cut));
                    if (j != null && j != i) out.add(List.of(j, i));
                }
                if (cut < w.length() && palindrome(w, cut, w.length() - 1)) {
                    Integer j = reversed.get(w.substring(0, cut));
                    if (j != null && j != i) out.add(List.of(i, j));
                }
            }
        }
        return out;
    }

    private boolean palindrome(String s, int i, int j) {
        while (i < j) if (s.charAt(i++) != s.charAt(j--)) return false;
        return true;
    }
}
