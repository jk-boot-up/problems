package com.jk.explore.problems.leetcode.p3136.v2;

import java.util.*;

public class ValidWord {

    public boolean isValid(String word) {
        if (word.length() < 3) return false;
        boolean vowel = false, consonant = false;
        for (char c : word.toCharArray()) {
            if ("aeiouAEIOU".indexOf(c) >= 0) vowel = true;
            else if (Character.isLetter(c)) consonant = true;
            else if (!Character.isDigit(c)) return false;
        }
        return vowel && consonant;
    }
}
