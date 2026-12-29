package com.jk.explore.problems.leetcode.p0736.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LispExpressionTest {

    private final LispExpression solution = new LispExpression();

    @Test
    void examples() {
        assertEquals(14, solution.evaluate("(let x 2 (mult x (let x 3 y 4 (add x y))))"));
        assertEquals(2, solution.evaluate("(let x 3 x 2 x)"));
        assertEquals(5, solution.evaluate("(let x 1 y 2 x (add x y) (add x y))"));
        assertEquals(6, solution.evaluate("(let x 2 (add (let x 3 (let x 4 x)) x))"));
        assertEquals(4, solution.evaluate("(let a1 3 b2 (add a1 1) b2)"));
        assertEquals(-12, solution.evaluate("(mult 3 -4)"));
    }
}
