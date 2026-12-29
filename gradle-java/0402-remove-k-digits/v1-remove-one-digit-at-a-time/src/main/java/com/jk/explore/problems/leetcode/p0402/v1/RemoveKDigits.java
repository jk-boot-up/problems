package com.jk.explore.problems.leetcode.p0402.v1;

import java.util.*;

public class RemoveKDigits {

    public String removeKdigits(String num, int k) {
        StringBuilder digits = new StringBuilder(num);
        for (int round = 0; round < k; round++) {
            int i = 0;
            while (i + 1 < digits.length() && digits.charAt(i) <= digits.charAt(i + 1)) i++;
            digits.deleteCharAt(i);
        }
        int zeros = 0;
        while (zeros < digits.length() - 1 && digits.charAt(zeros) == '0') zeros++;
        return digits.isEmpty() ? "0" : digits.substring(zeros);
    }
}
