package com.jk.explore.problems.leetcode.p0726.v1;

import java.util.TreeMap;

public class NumberOfAtoms {

    private String formula;
    private int at;

    public String countOfAtoms(String formula) {
        this.formula = formula;
        at = 0;
        StringBuilder out = new StringBuilder();
        parse().forEach((name, n) -> out.append(name).append(n > 1 ? n : ""));
        return out.toString();
    }

    private TreeMap<String, Integer> parse() {
        TreeMap<String, Integer> count = new TreeMap<>();
        while (at < formula.length() && formula.charAt(at) != ')') {
            if (formula.charAt(at) == '(') {
                at++;
                TreeMap<String, Integer> inner = parse();
                at++; // the closing bracket
                int times = number();
                inner.forEach((name, n) -> count.merge(name, n * times, Integer::sum));
            } else {
                int from = at++;
                while (at < formula.length() && Character.isLowerCase(formula.charAt(at))) at++;
                count.merge(formula.substring(from, at), number(), Integer::sum);
            }
        }
        return count;
    }

    private int number() {
        int n = 0;
        while (at < formula.length() && Character.isDigit(formula.charAt(at))) n = 10 * n + formula.charAt(at++) - '0';
        return Math.max(1, n);
    }
}
