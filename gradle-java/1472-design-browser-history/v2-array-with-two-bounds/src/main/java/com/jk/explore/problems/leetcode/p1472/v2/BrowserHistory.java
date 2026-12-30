package com.jk.explore.problems.leetcode.p1472.v2;

import java.util.ArrayList;
import java.util.List;

public class BrowserHistory {

    private final List<String> pages = new ArrayList<>();
    private int at, last;

    public BrowserHistory(String homepage) {
        pages.add(homepage);
    }

    public void visit(String url) {
        last = ++at;
        if (at < pages.size()) pages.set(at, url);
        else pages.add(url);
    }

    public String back(int steps) {
        at = Math.max(0, at - steps);
        return pages.get(at);
    }

    public String forward(int steps) {
        at = Math.min(last, at + steps);
        return pages.get(at);
    }
}
