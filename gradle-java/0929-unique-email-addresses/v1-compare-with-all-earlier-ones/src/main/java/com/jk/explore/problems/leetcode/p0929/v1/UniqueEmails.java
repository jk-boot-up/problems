package com.jk.explore.problems.leetcode.p0929.v1;

import java.util.*;

public class UniqueEmails {

    public int numUniqueEmails(String[] emails) {
        int count = 0;
        for (int i = 0; i < emails.length; i++) {
            int j = 0;
            while (j < i && !same(emails[i], emails[j])) j++;
            if (j == i) count++;
        }
        return count;
    }

    private boolean same(String a, String b) {
        int i = 0, j = 0;
        while (true) {
            i = skip(a, i);
            j = skip(b, j);
            if (a.charAt(i) != b.charAt(j)) return false;
            if (a.charAt(i) == '@') return a.substring(i).equals(b.substring(j));
            i++;
            j++;
        }
    }

    private int skip(String s, int i) {
        while (s.charAt(i) == '.') i++;
        return s.charAt(i) == '+' ? s.indexOf('@') : i;
    }
}
