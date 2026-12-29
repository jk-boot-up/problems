package com.jk.explore.problems.leetcode.p1802.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BoundedArrayMaximumTest {

    private final BoundedArrayMaximum solution = new BoundedArrayMaximum();

    @Test
    void examples() {
        assertEquals(2, solution.maxValue(4, 2, 6));
        assertEquals(3, solution.maxValue(6, 1, 10));
        assertEquals(24, solution.maxValue(1, 0, 24));
        assertEquals(7, solution.maxValue(3, 2, 18));
        assertEquals(1, solution.maxValue(5, 0, 5));
    }
}
