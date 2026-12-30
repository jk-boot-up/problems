package com.jk.explore.problems.leetcode.p0736.v1;

import java.util.ArrayList;
import java.util.List;

public class LispExpression {

    private record Scope(MyHashMap<String, Integer> values, Scope outer) {
        int get(String name) {
            return values.containsKey(name) ? values.get(name) : outer.get(name);
        }
    }

    public int evaluate(String expression) {
        return evaluate(expression, null);
    }

    private int evaluate(String e, Scope scope) {
        if (e.charAt(0) != '(') return Character.isLetter(e.charAt(0)) ? scope.get(e) : Integer.parseInt(e);
        List<String> parts = split(e.substring(1, e.length() - 1));
        if (!parts.get(0).equals("let")) {
            int a = evaluate(parts.get(1), scope), b = evaluate(parts.get(2), scope);
            return parts.get(0).equals("add") ? a + b : a * b;
        }
        Scope inner = new Scope(new MyHashMap<>(), scope);
        for (int i = 1; i + 1 < parts.size(); i += 2) inner.values().put(parts.get(i), evaluate(parts.get(i + 1), inner));
        return evaluate(parts.getLast(), inner);
    }

    private List<String> split(String s) {
        List<String> parts = new ArrayList<>();
        int depth = 0, from = 0;
        for (int i = 0; i <= s.length(); i++) {
            if (i == s.length() || s.charAt(i) == ' ' && depth == 0) {
                parts.add(s.substring(from, i));
                from = i + 1;
            } else if (s.charAt(i) == '(') depth++;
            else if (s.charAt(i) == ')') depth--;
        }
        return parts;
    }
}
