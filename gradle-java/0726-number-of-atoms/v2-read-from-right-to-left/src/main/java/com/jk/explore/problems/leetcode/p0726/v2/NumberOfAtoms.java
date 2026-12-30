package com.jk.explore.problems.leetcode.p0726.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;
import java.util.TreeMap;

public class NumberOfAtoms {

    public String countOfAtoms(String formula) {
        TreeMap<String, Integer> count = new TreeMap<>();
        Deque<Integer> multipliers = new ArrayDeque<>(List.of(1));
        int number = 0, place = 1, end = formula.length();
        for (int i = formula.length() - 1; i >= 0; i--) {
            char c = formula.charAt(i);
            if (Character.isLowerCase(c)) continue;
            if (Character.isDigit(c)) {
                number += (c - '0') * place;
                place *= 10;
                end = i;
                continue;
            }
            int times = Math.max(1, number) * multipliers.peek();
            if (c == ')') multipliers.push(times);
            else if (c == '(') multipliers.pop();
            else count.merge(formula.substring(i, end), times, Integer::sum);
            number = 0;
            place = 1;
            end = i;
        }
        StringBuilder out = new StringBuilder();
        count.forEach((name, n) -> out.append(name).append(n > 1 ? n : ""));
        return out.toString();
    }
}
