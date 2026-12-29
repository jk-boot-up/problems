package com.jk.explore.problems.leetcode.p3474.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GeneratedStringTest {

    private final GeneratedString solution = new GeneratedString();

    @Test
    void examples() {
        assertEquals("ababa", solution.generateString("TFTF", "ab"));
        assertEquals("", solution.generateString("TFTF", "abc"));
        assertEquals("a", solution.generateString("F", "d"));
        assertEquals("bb", solution.generateString("FF", "a"));
        assertEquals("baaba", solution.generateString("FTFF", "aa"));
    }
}
