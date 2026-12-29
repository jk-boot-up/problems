package com.jk.explore.problems.leetcode.p1021.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveOuterParenthesesTest {

    private final RemoveOuterParentheses solution = new RemoveOuterParentheses();

    @Test
    void examples() {
        assertEquals("()()()", solution.removeOuterParentheses("(()())(())"));
        assertEquals("()()()()(())", solution.removeOuterParentheses("(()())(())(()(()))"));
        assertEquals("", solution.removeOuterParentheses("()()"));
    }
}
