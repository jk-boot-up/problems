package com.jk.explore.problems.leetcode.p0686.v1;

import java.util.*;

public class RepeatedStringMatch {

    public int repeatedStringMatch(String a, String b) {
        int copies = (b.length() + a.length() - 1) / a.length();
        if (a.repeat(copies).contains(b)) return copies;
        return a.repeat(copies + 1).contains(b) ? copies + 1 : -1;
    }
}
