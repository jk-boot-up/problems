package com.jk.explore.problems.leetcode.p3174.v1;

import java.util.*;

public class ClearDigits {

    public String clearDigits(String s) {
        StringBuilder text = new StringBuilder(s);
        for (int i = 0; i < text.length(); ) {
            if (Character.isDigit(text.charAt(i))) {
                text.delete(i - 1, i + 1);
                i = 0;
            } else i++;
        }
        return text.toString();
    }
}
