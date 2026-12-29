package com.jk.explore.problems.leetcode.p0917.v2;

import java.util.*;

public class ReverseOnlyLetters {

    public String reverseOnlyLetters(String s) {
        char[] a = s.toCharArray();
        for (int l = 0, r = a.length - 1; l < r; ) {
            if (!Character.isLetter(a[l])) l++;
            else if (!Character.isLetter(a[r])) r--;
            else {
                char t = a[l];
                a[l++] = a[r];
                a[r--] = t;
            }
        }
        return new String(a);
    }
}
