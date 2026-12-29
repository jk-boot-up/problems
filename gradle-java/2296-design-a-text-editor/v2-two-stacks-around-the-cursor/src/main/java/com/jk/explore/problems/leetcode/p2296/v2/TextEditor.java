package com.jk.explore.problems.leetcode.p2296.v2;

import java.util.*;

public class TextEditor {

    private final StringBuilder left = new StringBuilder(), right = new StringBuilder(); // right is reversed

    public TextEditor() {
    }

    public void addText(String text) {
        left.append(text);
    }

    public int deleteText(int k) {
        int n = Math.min(k, left.length());
        left.setLength(left.length() - n);
        return n;
    }

    public String cursorLeft(int k) {
        move(left, right, k);
        return tail();
    }

    public String cursorRight(int k) {
        move(right, left, k);
        return tail();
    }

    private void move(StringBuilder from, StringBuilder to, int k) {
        for (; k > 0 && !from.isEmpty(); k--) {
            to.append(from.charAt(from.length() - 1));
            from.setLength(from.length() - 1);
        }
    }

    private String tail() {
        return left.substring(Math.max(0, left.length() - 10));
    }
}
