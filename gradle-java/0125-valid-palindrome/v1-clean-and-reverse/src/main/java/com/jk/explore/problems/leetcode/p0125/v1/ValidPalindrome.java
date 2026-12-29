package com.jk.explore.problems.leetcode.p0125.v1;

import java.util.*;

public class ValidPalindrome {

    public boolean isPalindrome(String s) {
        StringBuilder clean = new StringBuilder();
        for (char c : s.toCharArray()) if (Character.isLetterOrDigit(c)) clean.append(Character.toLowerCase(c));
        String text = clean.toString();
        return text.equals(clean.reverse().toString());
    }
}
