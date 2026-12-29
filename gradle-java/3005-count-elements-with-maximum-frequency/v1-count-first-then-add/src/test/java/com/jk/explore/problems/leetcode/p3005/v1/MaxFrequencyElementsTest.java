package com.jk.explore.problems.leetcode.p3005.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxFrequencyElementsTest {

    private final MaxFrequencyElements solution = new MaxFrequencyElements();

    @Test
    void examples() {
        assertEquals(4, solution.maxFrequencyElements(new int[]{1, 2, 2, 3, 1, 4}));
        assertEquals(5, solution.maxFrequencyElements(new int[]{1, 2, 3, 4, 5}));
        assertEquals(3, solution.maxFrequencyElements(new int[]{7, 7, 7, 1}));
    }
}
