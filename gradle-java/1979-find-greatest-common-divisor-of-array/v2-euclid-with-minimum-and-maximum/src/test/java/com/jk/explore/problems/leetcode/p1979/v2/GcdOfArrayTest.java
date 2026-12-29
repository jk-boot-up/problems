package com.jk.explore.problems.leetcode.p1979.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GcdOfArrayTest {

    private final GcdOfArray solution = new GcdOfArray();

    @Test
    void examples() {
        assertEquals(2, solution.findGCD(new int[]{2, 5, 6, 9, 10}));
        assertEquals(1, solution.findGCD(new int[]{7, 5, 6, 8, 3}));
        assertEquals(3, solution.findGCD(new int[]{3, 3}));
    }
}
