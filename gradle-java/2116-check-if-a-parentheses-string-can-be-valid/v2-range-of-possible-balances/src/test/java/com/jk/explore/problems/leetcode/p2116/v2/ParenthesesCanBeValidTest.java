package com.jk.explore.problems.leetcode.p2116.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ParenthesesCanBeValidTest {

    private final ParenthesesCanBeValid solution = new ParenthesesCanBeValid();

    @Test
    void examples() {
        assertTrue(solution.canBeValid("))()))", "010100"));
        assertTrue(solution.canBeValid("()()", "0000"));
        assertFalse(solution.canBeValid(")", "0"));
        assertTrue(solution.canBeValid("(((())(((())", "111111010111"));
        assertFalse(solution.canBeValid("))", "11"));
        assertFalse(solution.canBeValid("((", "11"));
    }
}
