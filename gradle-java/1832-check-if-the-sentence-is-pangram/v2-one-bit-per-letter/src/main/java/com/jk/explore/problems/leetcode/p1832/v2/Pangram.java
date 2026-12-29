package com.jk.explore.problems.leetcode.p1832.v2;

import java.util.*;

public class Pangram {

    public boolean checkIfPangram(String sentence) {
        int seen = 0;
        for (char c : sentence.toCharArray()) seen |= 1 << c - 'a';
        return seen == (1 << 26) - 1;
    }
}
