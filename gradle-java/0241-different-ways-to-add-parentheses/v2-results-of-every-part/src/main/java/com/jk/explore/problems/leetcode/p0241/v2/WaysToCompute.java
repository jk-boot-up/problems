package com.jk.explore.problems.leetcode.p0241.v2;

import java.util.ArrayList;
import java.util.List;

public class WaysToCompute {

    public List<Integer> diffWaysToCompute(String expression) {
        String[] numbers = expression.split("[-+*]");
        String operators = expression.replaceAll("[0-9]", "");
        int n = numbers.length;
        List<List<List<Integer>>> ways = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            ways.add(new ArrayList<>());
            for (int j = 0; j < n; j++) ways.get(i).add(new ArrayList<>());
            ways.get(i).get(i).add(Integer.parseInt(numbers[i]));
        }
        for (int width = 1; width < n; width++) {
            for (int i = 0; i + width < n; i++) {
                for (int k = i; k < i + width; k++) {
                    for (int a : ways.get(i).get(k)) {
                        for (int b : ways.get(k + 1).get(i + width)) {
                            char op = operators.charAt(k);
                            ways.get(i).get(i + width).add(op == '+' ? a + b : op == '-' ? a - b : a * b);
                        }
                    }
                }
            }
        }
        return ways.get(0).get(n - 1);
    }
}
