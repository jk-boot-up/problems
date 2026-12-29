package com.jk.explore.problems.leetcode.p0744.v1;

import java.util.*;

public class SmallestLetterGreaterThanTarget {

    public char nextGreatestLetter(char[] letters, char target) {
        for (char c : letters) if (c > target) return c;
        return letters[0];
    }
}
