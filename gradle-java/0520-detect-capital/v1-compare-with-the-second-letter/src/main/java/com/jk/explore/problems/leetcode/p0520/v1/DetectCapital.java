package com.jk.explore.problems.leetcode.p0520.v1;

import java.util.*;

public class DetectCapital {

    public boolean detectCapitalUse(String word) {
        if (word.length() == 1) return true;
        boolean upper = Character.isUpperCase(word.charAt(1));
        if (upper && Character.isLowerCase(word.charAt(0))) return false;
        for (int i = 2; i < word.length(); i++) if (Character.isUpperCase(word.charAt(i)) != upper) return false;
        return true;
    }
}
