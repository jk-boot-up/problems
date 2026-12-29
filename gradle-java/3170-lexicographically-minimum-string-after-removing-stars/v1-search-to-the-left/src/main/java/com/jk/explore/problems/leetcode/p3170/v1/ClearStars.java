package com.jk.explore.problems.leetcode.p3170.v1;

import java.util.*;

public class ClearStars {

    public String clearStars(String s) {
        char[] a = s.toCharArray();
        for (int i = 0; i < a.length; i++) {
            if (a[i] != '*') continue;
            int best = -1;
            for (int j = i - 1; j >= 0; j--) if (a[j] != '*' && (best < 0 || a[j] < a[best])) best = j;
            a[best] = '*';
        }
        return new String(a).replace("*", "");
    }
}
