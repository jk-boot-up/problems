package com.jk.explore.problems.leetcode.p0869.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReorderedPowerOfTwoTest {

    private final ReorderedPowerOfTwo solution = new ReorderedPowerOfTwo();

    @Test
    void examples() {
        assertTrue(solution.reorderedPowerOf2(1));
        assertFalse(solution.reorderedPowerOf2(10));
        assertTrue(solution.reorderedPowerOf2(61));
        assertTrue(solution.reorderedPowerOf2(821));
        assertFalse(solution.reorderedPowerOf2(1000000000));
    }
}
