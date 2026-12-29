package com.jk.explore.problems.leetcode.p2904.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestBeautifulSubstringTest {

    private final ShortestBeautifulSubstring solution = new ShortestBeautifulSubstring();

    @Test
    void examples() {
        assertEquals("11001", solution.shortestBeautifulSubstring("100011001", 3));
        assertEquals("11", solution.shortestBeautifulSubstring("1011", 2));
        assertEquals("", solution.shortestBeautifulSubstring("000", 1));
        assertEquals("1", solution.shortestBeautifulSubstring("0010", 1));
    }
}
