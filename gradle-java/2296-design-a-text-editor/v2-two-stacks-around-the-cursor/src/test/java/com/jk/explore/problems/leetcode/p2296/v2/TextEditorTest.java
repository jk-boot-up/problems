package com.jk.explore.problems.leetcode.p2296.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TextEditorTest {

    @Test
    void examples() {
        TextEditor e = new TextEditor();
        e.addText("leetcode");
        assertEquals(4, e.deleteText(4));
        e.addText("practice");
        assertEquals("etpractice", e.cursorRight(3));
        assertEquals("leet", e.cursorLeft(8));
        assertEquals(4, e.deleteText(10));
        assertEquals("", e.cursorLeft(2));
        assertEquals("practi", e.cursorRight(6));
    }
}
