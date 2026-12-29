package com.jk.explore.problems.leetcode.p0415.v1;

import java.util.*;

public class AddStrings {

    public String addStrings(String num1, String num2) {
        int n = Math.max(num1.length(), num2.length());
        String a = "0".repeat(n - num1.length()) + num1, b = "0".repeat(n - num2.length()) + num2;
        char[] sum = new char[n + 1];
        int carry = 0;
        for (int i = n - 1; i >= 0; i--) {
            carry += a.charAt(i) - '0' + b.charAt(i) - '0';
            sum[i + 1] = (char) ('0' + carry % 10);
            carry /= 10;
        }
        sum[0] = '1';
        return carry == 1 ? new String(sum) : new String(sum, 1, n);
    }
}
