package com.jk.explore.problems.leetcode.p0058.v1;

import java.util.*;

public class LengthOfLastWord {

    public int lengthOfLastWord(String s) {
        String[] words = s.trim().split(" +");
        return words[words.length - 1].length();
    }
}
