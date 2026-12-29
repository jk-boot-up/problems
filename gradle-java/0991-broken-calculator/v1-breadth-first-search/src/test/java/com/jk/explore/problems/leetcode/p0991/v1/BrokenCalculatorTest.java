package com.jk.explore.problems.leetcode.p0991.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BrokenCalculatorTest {

    private final BrokenCalculator solution = new BrokenCalculator();

    @Test
    void examples() {
        assertEquals(2, solution.brokenCalc(2, 3));
        assertEquals(2, solution.brokenCalc(5, 8));
        assertEquals(3, solution.brokenCalc(3, 10));
        assertEquals(7, solution.brokenCalc(10, 3));
    }
}
