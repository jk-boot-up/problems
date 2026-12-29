package com.jk.explore.problems.leetcode.p3191.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FlipThreeToOnesTest {

    private final FlipThreeToOnes solution = new FlipThreeToOnes();

    @Test
    void examples() {
        assertEquals(3, solution.minOperations(new int[]{0, 1, 1, 1, 0, 0}));
        assertEquals(-1, solution.minOperations(new int[]{0, 1, 1, 1}));
        assertEquals(0, solution.minOperations(new int[]{1, 1, 1}));
        assertEquals(1, solution.minOperations(new int[]{0, 0, 0}));
    }
}
