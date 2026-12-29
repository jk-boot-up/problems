package com.jk.explore.problems.leetcode.p0344.v1;

import java.util.*;

public class ReverseString {

    public void reverseString(char[] s) {
        char[] copy = s.clone();
        for (int i = 0; i < s.length; i++) s[i] = copy[s.length - 1 - i];
    }
}
