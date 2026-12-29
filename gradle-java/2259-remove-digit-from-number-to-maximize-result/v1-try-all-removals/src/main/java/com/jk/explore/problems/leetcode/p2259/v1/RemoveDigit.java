package com.jk.explore.problems.leetcode.p2259.v1;

import java.util.*;

public class RemoveDigit {

    public String removeDigit(String number, char digit) {
        String best = "";
        for (int i = 0; i < number.length(); i++) {
            if (number.charAt(i) != digit) continue;
            String candidate = number.substring(0, i) + number.substring(i + 1);
            if (candidate.compareTo(best) > 0) best = candidate;
        }
        return best;
    }
}
