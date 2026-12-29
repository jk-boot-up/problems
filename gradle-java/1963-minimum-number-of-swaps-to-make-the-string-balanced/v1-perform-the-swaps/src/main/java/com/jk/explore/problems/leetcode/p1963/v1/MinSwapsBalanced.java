package com.jk.explore.problems.leetcode.p1963.v1;

import java.util.*;

public class MinSwapsBalanced {

    public int minSwaps(String s) {
        char[] c = s.toCharArray();
        int swaps = 0, balance = 0, right = c.length - 1;
        for (int i = 0; i < c.length; i++) {
            balance += c[i] == '[' ? 1 : -1;
            if (balance >= 0) continue;
            while (c[right] != '[') right--;
            c[i] = '[';
            c[right] = ']';
            swaps++;
            balance = 1;
        }
        return swaps;
    }
}
