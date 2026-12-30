package com.jk.explore.problems.leetcode.p0736.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class LispExpression {

    private String s;
    private int at;
    private MyHashMap<String, Deque<Integer>> values;

    public int evaluate(String expression) {
        s = expression;
        at = 0;
        values = new MyHashMap<>();
        return read();
    }

    private int read() {
        if (s.charAt(at) != '(') {
            String t = token();
            return Character.isLetter(t.charAt(0)) ? values.get(t).peek() : Integer.parseInt(t);
        }
        at++;
        String operation = token();
        int result;
        if (operation.equals("let")) result = let();
        else {
            at++;
            int a = read();
            at++;
            int b = read();
            result = operation.equals("add") ? a + b : a * b;
        }
        at++; // closing parenthesis
        return result;
    }

    private int let() {
        List<String> assigned = new ArrayList<>();
        int result;
        while (true) {
            at++;
            if (!Character.isLetter(s.charAt(at))) {
                result = read();
                break;
            }
            String name = token();
            if (s.charAt(at) == ')') {
                result = values.get(name).peek();
                break;
            }
            at++;
            int value = read();
            values.computeIfAbsent(name, k -> new ArrayDeque<>()).push(value);
            assigned.add(name);
        }
        for (String name : assigned) values.get(name).pop();
        return result;
    }

    private String token() {
        int from = at;
        while (at < s.length() && s.charAt(at) != ' ' && s.charAt(at) != ')') at++;
        return s.substring(from, at);
    }
}
