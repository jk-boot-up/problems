package com.jk.explore.problems.leetcode.p0438.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class FindAllAnagrams {

    public List<Integer> findAnagrams(String s, String p) {
        char[] wanted = sorted(p);
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i + p.length() <= s.length(); i++)
            if (Arrays.equals(sorted(s.substring(i, i + p.length())), wanted)) out.add(i);
        return out;
    }

    private char[] sorted(String text) {
        char[] letters = text.toCharArray();
        Arrays.sort(letters);
        return letters;
    }
}
