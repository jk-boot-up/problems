package com.jk.explore.problems.leetcode.p0241.v1;

import java.util.ArrayList;
import java.util.List;

public class WaysToCompute {

    public List<Integer> diffWaysToCompute(String expression) {
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < expression.length(); i++) {
            char op = expression.charAt(i);
            if (Character.isDigit(op)) continue;
            for (int a : diffWaysToCompute(expression.substring(0, i)))
                for (int b : diffWaysToCompute(expression.substring(i + 1))) out.add(op == '+' ? a + b : op == '-' ? a - b : a * b);
        }
        if (out.isEmpty()) out.add(Integer.parseInt(expression));
        return out;
    }
}
