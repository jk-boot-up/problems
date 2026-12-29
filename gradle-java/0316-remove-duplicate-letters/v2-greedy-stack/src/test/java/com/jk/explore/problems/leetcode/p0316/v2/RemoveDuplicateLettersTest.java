package com.jk.explore.problems.leetcode.p0316.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveDuplicateLettersTest {

    private final RemoveDuplicateLetters solution = new RemoveDuplicateLetters();

    @Test
    void examples() {
        assertEquals("abc", solution.removeDuplicateLetters("bcabc"));
        assertEquals("acdb", solution.removeDuplicateLetters("cbacdcbc"));
        assertEquals("a", solution.removeDuplicateLetters("aaa"));
        assertEquals("bac", solution.removeDuplicateLetters("bbcaac"));
    }
}
