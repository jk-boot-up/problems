package com.jk.explore.problems.leetcode.p3345.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DivisibleDigitProductTest {

    private final DivisibleDigitProduct solution = new DivisibleDigitProduct();

    @Test
    void examples() {
        assertEquals(10, solution.smallestNumber(10, 2));
        assertEquals(16, solution.smallestNumber(15, 3));
        assertEquals(20, solution.smallestNumber(11, 10));
        assertEquals(100, solution.smallestNumber(100, 7));
        assertEquals(7, solution.smallestNumber(1, 7));
    }
}
