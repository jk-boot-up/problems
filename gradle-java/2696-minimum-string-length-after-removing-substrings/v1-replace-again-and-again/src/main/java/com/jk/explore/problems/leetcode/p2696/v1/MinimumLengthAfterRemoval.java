package com.jk.explore.problems.leetcode.p2696.v1;

import java.util.*;

public class MinimumLengthAfterRemoval {

    public int minLength(String s) {
        while (s.contains("AB") || s.contains("CD")) s = s.replace("AB", "").replace("CD", "");
        return s.length();
    }
}
