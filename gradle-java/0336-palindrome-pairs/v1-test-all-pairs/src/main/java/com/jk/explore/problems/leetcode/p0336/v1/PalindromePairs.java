package com.jk.explore.problems.leetcode.p0336.v1;

import java.util.ArrayList;
import java.util.List;

public class PalindromePairs {

    public List<List<Integer>> palindromePairs(String[] words) {
        List<List<Integer>> out = new ArrayList<>();
        for (int i = 0; i < words.length; i++)
            for (int j = 0; j < words.length; j++)
                if (i != j && palindrome(words[i], words[j])) out.add(List.of(i, j));
        return out;
    }

    private boolean palindrome(String a, String b) {
        int n = a.length() + b.length();
        for (int i = 0; i < n / 2; i++) if (at(a, b, i) != at(a, b, n - 1 - i)) return false;
        return true;
    }

    private char at(String a, String b, int i) {
        return i < a.length() ? a.charAt(i) : b.charAt(i - a.length());
    }
}
