package com.jk.explore.problems.leetcode.p2965.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MissingAndRepeatedTest {

    private final MissingAndRepeated solution = new MissingAndRepeated();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 4}, solution.findMissingAndRepeatedValues(new int[][]{{1, 3}, {2, 2}}));
        assertArrayEquals(new int[]{9, 5}, solution.findMissingAndRepeatedValues(new int[][]{{9, 1, 7}, {8, 9, 2}, {3, 4, 6}}));
        assertArrayEquals(new int[]{1, 4}, solution.findMissingAndRepeatedValues(new int[][]{{1, 1}, {2, 3}}));
    }
}
