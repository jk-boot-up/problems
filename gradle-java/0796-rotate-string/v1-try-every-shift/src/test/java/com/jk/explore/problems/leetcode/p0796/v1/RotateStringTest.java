package com.jk.explore.problems.leetcode.p0796.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RotateStringTest {

    private final RotateString solution = new RotateString();

    @Test
    void examples() {
        assertTrue(solution.rotateString("abcde", "cdeab"));
        assertFalse(solution.rotateString("abcde", "abced"));
        assertFalse(solution.rotateString("aa", "a"));
        assertTrue(solution.rotateString("aab", "aba"));
        assertTrue(solution.rotateString("x", "x"));
    }
}
