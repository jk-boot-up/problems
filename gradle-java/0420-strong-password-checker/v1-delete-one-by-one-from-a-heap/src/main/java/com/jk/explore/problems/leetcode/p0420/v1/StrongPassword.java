package com.jk.explore.problems.leetcode.p0420.v1;

import java.util.Comparator;
import java.util.PriorityQueue;

public class StrongPassword {

    public int strongPasswordChecker(String password) {
        int n = password.length(), kinds = 0, replacements = 0;
        PriorityQueue<Integer> runs = new PriorityQueue<>(Comparator.comparingInt((Integer x) -> x % 3).thenComparingInt(x -> x));
        for (int i = 0, j; i < n; i = j) {
            char c = password.charAt(i);
            kinds |= Character.isLowerCase(c) ? 1 : Character.isUpperCase(c) ? 2 : Character.isDigit(c) ? 4 : 0;
            for (j = i; j < n && password.charAt(j) == c; ) j++;
            if (j - i >= 3) runs.add(j - i);
        }
        int missing = 3 - Integer.bitCount(kinds);
        if (n < 6) return Math.max(6 - n, missing);
        int delete = Math.max(0, n - 20);
        for (int k = 0; k < delete && !runs.isEmpty(); k++) {
            int length = runs.poll() - 1;
            if (length >= 3) runs.add(length);
        }
        for (int length : runs) replacements += length / 3;
        return delete + Math.max(replacements, missing);
    }
}
