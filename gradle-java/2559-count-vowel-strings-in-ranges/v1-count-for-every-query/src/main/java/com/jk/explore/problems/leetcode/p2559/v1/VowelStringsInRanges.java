package com.jk.explore.problems.leetcode.p2559.v1;

import java.util.*;

public class VowelStringsInRanges {

    public int[] vowelStrings(String[] words, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int q = 0; q < queries.length; q++)
            for (int i = queries[q][0]; i <= queries[q][1]; i++) if (words[i].matches("[aeiou](.*[aeiou])?")) answer[q]++;
        return answer;
    }
}
