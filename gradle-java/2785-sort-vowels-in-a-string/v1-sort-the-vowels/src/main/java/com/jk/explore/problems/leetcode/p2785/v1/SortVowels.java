package com.jk.explore.problems.leetcode.p2785.v1;

import java.util.Arrays;

public class SortVowels {

    public String sortVowels(String s) {
        char[] out = s.toCharArray(), vowels = new char[out.length];
        int size = 0, next = 0;
        for (char c : out) if (isVowel(c)) vowels[size++] = c;
        Arrays.sort(vowels, 0, size);
        for (int i = 0; i < out.length; i++) if (isVowel(out[i])) out[i] = vowels[next++];
        return new String(out);
    }

    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }
}
