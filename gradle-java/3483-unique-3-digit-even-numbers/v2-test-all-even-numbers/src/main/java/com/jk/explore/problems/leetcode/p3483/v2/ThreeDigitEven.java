package com.jk.explore.problems.leetcode.p3483.v2;

import java.util.*;

public class ThreeDigitEven {

    public int totalNumbers(int[] digits) {
        int[] stock = new int[10];
        for (int d : digits) stock[d]++;
        int count = 0;
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            stock[a]--;
            stock[b]--;
            stock[c]--;
            if (stock[a] >= 0 && stock[b] >= 0 && stock[c] >= 0) count++;
            stock[a]++;
            stock[b]++;
            stock[c]++;
        }
        return count;
    }
}
