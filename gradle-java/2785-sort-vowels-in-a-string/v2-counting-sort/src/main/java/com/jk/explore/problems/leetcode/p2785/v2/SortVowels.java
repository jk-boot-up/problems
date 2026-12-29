package com.jk.explore.problems.leetcode.p2785.v2;

import java.util.*;

public class SortVowels {

    public String sortVowels(String s) {
        final String vowels = "AEIOUaeiou";
        int[] count = new int[10];
        for (char c : s.toCharArray()) if (vowels.indexOf(c) >= 0) count[vowels.indexOf(c)]++;
        char[] out = s.toCharArray();
        int next = 0;
        for (int i = 0; i < out.length; i++) {
            if (vowels.indexOf(out[i]) < 0) continue;
            while (count[next] == 0) next++;
            out[i] = vowels.charAt(next);
            count[next]--;
        }
        return new String(out);
    }
}
