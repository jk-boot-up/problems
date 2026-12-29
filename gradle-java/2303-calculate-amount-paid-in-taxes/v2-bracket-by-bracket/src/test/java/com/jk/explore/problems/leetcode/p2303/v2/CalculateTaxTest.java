package com.jk.explore.problems.leetcode.p2303.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CalculateTaxTest {

    private final CalculateTax solution = new CalculateTax();

    @Test
    void examples() {
        assertEquals(2.65, solution.calculateTax(new int[][]{{3, 50}, {7, 10}, {12, 25}}, 10), 1e-5);
        assertEquals(0.25, solution.calculateTax(new int[][]{{1, 0}, {4, 25}, {5, 50}}, 2), 1e-5);
        assertEquals(0.0, solution.calculateTax(new int[][]{{2, 50}}, 0), 1e-5);
    }
}
