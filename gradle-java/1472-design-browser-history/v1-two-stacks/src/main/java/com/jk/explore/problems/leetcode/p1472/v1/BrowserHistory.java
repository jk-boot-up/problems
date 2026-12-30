package com.jk.explore.problems.leetcode.p1472.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class BrowserHistory {

    private final Deque<String> behind = new ArrayDeque<>(), ahead = new ArrayDeque<>();
    private String current;

    public BrowserHistory(String homepage) {
        current = homepage;
    }

    public void visit(String url) {
        behind.push(current);
        current = url;
        ahead.clear();
    }

    public String back(int steps) {
        for (; steps > 0 && !behind.isEmpty(); steps--) {
            ahead.push(current);
            current = behind.pop();
        }
        return current;
    }

    public String forward(int steps) {
        for (; steps > 0 && !ahead.isEmpty(); steps--) {
            behind.push(current);
            current = ahead.pop();
        }
        return current;
    }
}
