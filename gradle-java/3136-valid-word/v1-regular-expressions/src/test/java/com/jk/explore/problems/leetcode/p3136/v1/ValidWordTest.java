package com.jk.explore.problems.leetcode.p3136.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ValidWordTest {

    private final ValidWord solution = new ValidWord();

    @Test
    void examples() {
        assertTrue(solution.isValid("234Adas"));
        assertFalse(solution.isValid("b3"));
        assertFalse(solution.isValid("a3$e"));
        assertFalse(solution.isValid("aei"));
        assertFalse(solution.isValid("123"));
        assertTrue(solution.isValid("UuE6b"));
    }
}
