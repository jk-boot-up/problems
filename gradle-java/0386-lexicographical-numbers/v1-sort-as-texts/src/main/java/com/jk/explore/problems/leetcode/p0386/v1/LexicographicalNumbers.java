package com.jk.explore.problems.leetcode.p0386.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class LexicographicalNumbers {

    public List<Integer> lexicalOrder(int n) {
        String[] texts = new String[n];
        for (int i = 0; i < n; i++) texts[i] = String.valueOf(i + 1);
        Arrays.sort(texts);
        List<Integer> out = new ArrayList<>();
        for (String text : texts) out.add(Integer.parseInt(text));
        return out;
    }
}
