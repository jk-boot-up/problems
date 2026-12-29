package com.jk.explore.problems.leetcode.p3483.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ThreeDigitEvenTest {

    private final ThreeDigitEven solution = new ThreeDigitEven();

    @Test
    void examples() {
        assertEquals(12, solution.totalNumbers(new int[]{1, 2, 3, 4}));
        assertEquals(2, solution.totalNumbers(new int[]{0, 2, 2}));
        assertEquals(1, solution.totalNumbers(new int[]{6, 6, 6}));
        assertEquals(0, solution.totalNumbers(new int[]{1, 3, 5}));
    }
}
