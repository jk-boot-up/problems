package com.jk.explore.problems.leetcode.p0043.v1;

import java.util.*;

public class MultiplyStrings {

    public String multiply(String num1, String num2) {
        if (num1.equals("0") || num2.equals("0")) return "0";
        String total = "";
        for (char digit : num2.toCharArray()) {
            total += "0";
            for (int times = digit - '0'; times > 0; times--) total = add(total, num1);
        }
        int start = 0;
        while (total.charAt(start) == '0') start++;
        return total.substring(start);
    }

    private String add(String a, String b) {
        StringBuilder sum = new StringBuilder();
        int carry = 0;
        for (int i = a.length() - 1, j = b.length() - 1; i >= 0 || j >= 0 || carry > 0; i--, j--) {
            if (i >= 0) carry += a.charAt(i) - '0';
            if (j >= 0) carry += b.charAt(j) - '0';
            sum.append(carry % 10);
            carry /= 10;
        }
        return sum.reverse().toString();
    }
}
