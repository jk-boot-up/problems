package com.jk.explore.problems.leetcode.p1832.v1;

import java.util.*;

public class Pangram {

    public boolean checkIfPangram(String sentence) {
        for (char c = 'a'; c <= 'z'; c++) if (sentence.indexOf(c) < 0) return false;
        return true;
    }
}
