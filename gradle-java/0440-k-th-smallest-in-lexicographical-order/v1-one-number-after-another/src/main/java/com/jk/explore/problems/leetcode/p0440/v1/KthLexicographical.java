package com.jk.explore.problems.leetcode.p0440.v1;

import java.util.*;

public class KthLexicographical {

    public int findKthNumber(int n, int k) {
        long x = 1;
        for (int i = 1; i < k; i++) {
            if (10 * x <= n) x *= 10;
            else {
                while (x % 10 == 9 || x == n) x /= 10;
                x++;
            }
        }
        return (int) x;
    }
}
