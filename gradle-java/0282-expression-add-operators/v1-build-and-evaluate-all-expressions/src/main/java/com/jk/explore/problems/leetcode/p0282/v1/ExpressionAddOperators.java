package com.jk.explore.problems.leetcode.p0282.v1;

import java.util.ArrayList;
import java.util.List;

public class ExpressionAddOperators {

    public List<String> addOperators(String num, int target) {
        List<String> out = new ArrayList<>();
        build(num, 1, new StringBuilder(num.substring(0, 1)), target, out);
        return out;
    }

    private void build(String num, int i, StringBuilder text, int target, List<String> out) {
        if (i == num.length()) {
            if (hits(text, target)) out.add(text.toString());
            return;
        }
        int length = text.length();
        for (String op : new String[]{"", "+", "-", "*"}) {
            text.append(op).append(num.charAt(i));
            build(num, i + 1, text, target, out);
            text.setLength(length);
        }
    }

    private boolean hits(StringBuilder text, int target) {
        long sum = 0, product = 1;
        char before = '+';
        for (int i = 0; i < text.length(); i++) {
            int start = i;
            long number = 0;
            while (i < text.length() && Character.isDigit(text.charAt(i))) number = 10 * number + text.charAt(i++) - '0';
            if (i - start > 1 && text.charAt(start) == '0') return false;
            if (before == '*') product *= number;
            else {
                if (start > 0) sum += product;
                product = before == '+' ? number : -number;
            }
            if (i < text.length()) before = text.charAt(i);
        }
        return sum + product == target;
    }
}
