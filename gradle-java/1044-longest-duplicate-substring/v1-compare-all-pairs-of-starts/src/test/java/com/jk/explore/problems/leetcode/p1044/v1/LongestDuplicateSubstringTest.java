package com.jk.explore.problems.leetcode.p1044.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestDuplicateSubstringTest {

    private final LongestDuplicateSubstring solution = new LongestDuplicateSubstring();

    @Test
    void examples() {
        assertEquals("ana", solution.longestDupSubstring("banana"));
        assertEquals("", solution.longestDupSubstring("abcd"));
        assertEquals("aaaa", solution.longestDupSubstring("aaaaa"));
        assertEquals("abc", solution.longestDupSubstring("abcxabcy"));
        assertEquals(299, solution.longestDupSubstring("a".repeat(300)).length());
    }
}
