package com.jk.explore.problems.leetcode.p1163.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LastSubstringTest {

    private final LastSubstring solution = new LastSubstring();

    @Test
    void examples() {
        assertEquals("bab", solution.lastSubstring("abab"));
        assertEquals("tcode", solution.lastSubstring("leetcode"));
        assertEquals("zz", solution.lastSubstring("azbzz"));
        assertEquals("aaaa", solution.lastSubstring("aaaa"));
        assertEquals("cb", solution.lastSubstring("cacacb"));
    }
}
