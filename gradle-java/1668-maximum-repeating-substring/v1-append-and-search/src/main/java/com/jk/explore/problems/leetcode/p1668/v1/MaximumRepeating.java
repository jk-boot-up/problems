package com.jk.explore.problems.leetcode.p1668.v1;

import java.util.*;

public class MaximumRepeating {

    public int maxRepeating(String sequence, String word) {
        int k = 0;
        String pattern = word;
        while (sequence.contains(pattern)) {
            pattern += word;
            k++;
        }
        return k;
    }
}
