package com.jk.explore.problems.leetcode.p0941.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ValidMountainTest {

    private final ValidMountain solution = new ValidMountain();

    @Test
    void examples() {
        assertFalse(solution.validMountainArray(new int[]{2, 1}));
        assertFalse(solution.validMountainArray(new int[]{3, 5, 5}));
        assertTrue(solution.validMountainArray(new int[]{0, 3, 2, 1}));
        assertFalse(solution.validMountainArray(new int[]{1, 2, 3}));
        assertFalse(solution.validMountainArray(new int[]{5}));
        assertFalse(solution.validMountainArray(new int[]{1, 3, 2, 4, 1}));
    }
}
