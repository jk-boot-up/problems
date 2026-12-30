package com.jk.explore.problems.leetcode.p0150.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class EvaluateRPN {

    public int evalRPN(String[] tokens) {
        List<String> list = new ArrayList<>(Arrays.asList(tokens));
        int i = 0;
        while (list.size() > 1) {
            while (!"+-*/".contains(list.get(i))) i++;
            int a = Integer.parseInt(list.get(i - 2)), b = Integer.parseInt(list.get(i - 1));
            int value = switch (list.get(i)) {
                case "+" -> a + b;
                case "-" -> a - b;
                case "*" -> a * b;
                default -> a / b;
            };
            list.set(i - 2, String.valueOf(value));
            list.subList(i - 1, i + 1).clear();
            i--;
        }
        return Integer.parseInt(list.getFirst());
    }
}
