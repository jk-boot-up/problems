package com.jk.explore.problems.leetcode.p1910.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveOccurrencesTest {

    private final RemoveOccurrences solution = new RemoveOccurrences();

    @Test
    void examples() {
        assertEquals("dab", solution.removeOccurrences("daabcbaabcbc", "abc"));
        assertEquals("ab", solution.removeOccurrences("axxxxyyyyb", "xy"));
        assertEquals("", solution.removeOccurrences("aaaa", "a"));
        assertEquals("ab", solution.removeOccurrences("ab", "abc"));
    }
}
