package com.jk.explore.problems.leetcode.p0788.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RotatedDigitsTest {

    private final RotatedDigits solution = new RotatedDigits();

    @Test
    void examples() {
        assertEquals(4, solution.rotatedDigits(10));
        assertEquals(0, solution.rotatedDigits(1));
        assertEquals(1, solution.rotatedDigits(2));
        assertEquals(40, solution.rotatedDigits(100));
        assertEquals(247, solution.rotatedDigits(857));
    }
}
