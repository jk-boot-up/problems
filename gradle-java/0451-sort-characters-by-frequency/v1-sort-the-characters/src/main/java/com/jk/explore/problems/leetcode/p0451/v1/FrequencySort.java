package com.jk.explore.problems.leetcode.p0451.v1;

import java.util.*;

public class FrequencySort {

    public String frequencySort(String s) {
        int[] count = new int[128];
        List<Character> letters = new ArrayList<>();
        for (char c : s.toCharArray()) {
            count[c]++;
            letters.add(c);
        }
        letters.sort((a, b) -> count[a] != count[b] ? count[b] - count[a] : a - b);
        StringBuilder out = new StringBuilder();
        for (char c : letters) out.append(c);
        return out.toString();
    }
}
