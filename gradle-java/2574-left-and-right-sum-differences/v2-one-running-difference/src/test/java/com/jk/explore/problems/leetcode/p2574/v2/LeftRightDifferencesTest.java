package com.jk.explore.problems.leetcode.p2574.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LeftRightDifferencesTest {

    private final LeftRightDifferences solution = new LeftRightDifferences();

    @Test
    void examples() {
        assertArrayEquals(new int[]{15, 1, 11, 22}, solution.leftRightDifference(new int[]{10, 4, 8, 3}));
        assertArrayEquals(new int[]{0}, solution.leftRightDifference(new int[]{1}));
    }
}
