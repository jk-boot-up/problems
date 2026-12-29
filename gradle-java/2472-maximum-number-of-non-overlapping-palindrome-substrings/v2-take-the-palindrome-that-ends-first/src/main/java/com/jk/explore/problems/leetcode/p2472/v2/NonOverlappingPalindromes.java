package com.jk.explore.problems.leetcode.p2472.v2;

import java.util.*;

public class NonOverlappingPalindromes {

    public int maxPalindromes(String s, int k) {
        int count = 0, free = 0;
        for (int end = k; end <= s.length(); end++) {
            if (!palindrome(s, end - k, end - 1, free) && !palindrome(s, end - k - 1, end - 1, free)) continue;
            count++;
            free = end;
        }
        return count;
    }

    private boolean palindrome(String s, int i, int j, int free) {
        if (i < free) return false;
        while (i < j && s.charAt(i) == s.charAt(j)) {
            i++;
            j--;
        }
        return i >= j;
    }
}
