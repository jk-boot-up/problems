package com.jk.explore.problems.leetcode.p2296.v1;

import java.util.*;

public class TextEditor {

    private final StringBuilder text = new StringBuilder();
    private int cursor;

    public TextEditor() {
    }

    public void addText(String s) {
        text.insert(cursor, s);
        cursor += s.length();
    }

    public int deleteText(int k) {
        int from = Math.max(0, cursor - k), deleted = cursor - from;
        text.delete(from, cursor);
        cursor = from;
        return deleted;
    }

    public String cursorLeft(int k) {
        cursor = Math.max(0, cursor - k);
        return text.substring(Math.max(0, cursor - 10), cursor);
    }

    public String cursorRight(int k) {
        cursor = Math.min(text.length(), cursor + k);
        return text.substring(Math.max(0, cursor - 10), cursor);
    }
}
