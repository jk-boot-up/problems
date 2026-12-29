package com.jk.explore.problems.leetcode.p3471.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AlmostMissingTest {

    private final AlmostMissing solution = new AlmostMissing();

    @Test
    void examples() {
        assertEquals(7, solution.largestInteger(new int[]{3, 9, 2, 1, 7}, 3));
        assertEquals(3, solution.largestInteger(new int[]{3, 9, 7, 2, 1, 7}, 4));
        assertEquals(-1, solution.largestInteger(new int[]{0, 0}, 1));
        assertEquals(4, solution.largestInteger(new int[]{4, 4}, 2));
    }
}
