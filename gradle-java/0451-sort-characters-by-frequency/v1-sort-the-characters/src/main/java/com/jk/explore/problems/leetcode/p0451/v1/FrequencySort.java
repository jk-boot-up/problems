package com.jk.explore.problems.leetcode.p0451.v1;

import java.util.ArrayList;
import java.util.List;

public class FrequencySort {

    public String frequencySort(String s) {
        int[] count = new int[128];
        List<Character> letters = new ArrayList<>();
        for (char c : s.toCharArray()) {
            count[c]++;
            letters.add(c);
        }
        letters.sort((a, b) -> count[a] != count[b] ? Integer.compare(count[b], count[a]) : Integer.compare(a, b));
        StringBuilder out = new StringBuilder();
        for (char c : letters) out.append(c);
        return out.toString();
    }
}
