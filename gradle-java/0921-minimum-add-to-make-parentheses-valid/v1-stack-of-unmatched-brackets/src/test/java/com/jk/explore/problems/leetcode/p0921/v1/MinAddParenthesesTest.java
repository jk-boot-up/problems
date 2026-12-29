package com.jk.explore.problems.leetcode.p0921.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinAddParenthesesTest {

    private final MinAddParentheses solution = new MinAddParentheses();

    @Test
    void examples() {
        assertEquals(1, solution.minAddToMakeValid("())"));
        assertEquals(3, solution.minAddToMakeValid("((("));
        assertEquals(4, solution.minAddToMakeValid("()))(("));
        assertEquals(0, solution.minAddToMakeValid("(())"));
    }
}
