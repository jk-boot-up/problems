package com.jk.explore.problems.leetcode.p1492.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KthFactorTest {

    private final KthFactor solution = new KthFactor();

    @Test
    void examples() {
        assertEquals(3, solution.kthFactor(12, 3));
        assertEquals(7, solution.kthFactor(7, 2));
        assertEquals(-1, solution.kthFactor(4, 4));
        assertEquals(1, solution.kthFactor(1, 1));
        assertEquals(4, solution.kthFactor(16, 3));
        assertEquals(1000, solution.kthFactor(1000, 16));
        assertEquals(12, solution.kthFactor(12, 6));
    }
}
