package com.jk.explore.problems.leetcode.p3174.v2;

import java.util.*;

public class ClearDigits {

    public String clearDigits(String s) {
        StringBuilder letters = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) letters.setLength(letters.length() - 1);
            else letters.append(c);
        }
        return letters.toString();
    }
}
