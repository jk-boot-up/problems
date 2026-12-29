package com.jk.explore.problems.leetcode.p3020.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SquarePatternTest {

    private final SquarePattern solution = new SquarePattern();

    @Test
    void examples() {
        assertEquals(3, solution.maximumLength(new int[]{5, 4, 1, 2, 2}));
        assertEquals(1, solution.maximumLength(new int[]{1, 3, 2, 4}));
        assertEquals(5, solution.maximumLength(new int[]{1, 1, 1, 1, 1, 1}));
        assertEquals(5, solution.maximumLength(new int[]{2, 2, 4, 4, 16, 16}));
        assertEquals(1, solution.maximumLength(new int[]{1000000000, 1000000000}));
    }
}
