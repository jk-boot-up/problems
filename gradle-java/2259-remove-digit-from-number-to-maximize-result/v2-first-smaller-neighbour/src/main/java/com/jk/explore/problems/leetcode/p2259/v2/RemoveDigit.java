package com.jk.explore.problems.leetcode.p2259.v2;

import java.util.*;

public class RemoveDigit {

    public String removeDigit(String number, char digit) {
        int cut = -1;
        for (int i = 0; i < number.length(); i++) {
            if (number.charAt(i) != digit) continue;
            cut = i;
            if (i + 1 < number.length() && number.charAt(i + 1) > digit) break;
        }
        return number.substring(0, cut) + number.substring(cut + 1);
    }
}
