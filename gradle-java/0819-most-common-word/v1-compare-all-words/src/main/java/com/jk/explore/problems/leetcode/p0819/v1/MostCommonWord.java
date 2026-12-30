package com.jk.explore.problems.leetcode.p0819.v1;

import java.util.Arrays;

public class MostCommonWord {

    public String mostCommonWord(String paragraph, String[] banned) {
        String[] words = paragraph.toLowerCase().split("[^a-z]+");
        String best = "";
        int most = 0;
        for (String w : words) {
            if (w.isEmpty() || Arrays.asList(banned).contains(w)) continue;
            int count = 0;
            for (String x : words) if (x.equals(w)) count++;
            if (count > most) {
                most = count;
                best = w;
            }
        }
        return best;
    }
}
