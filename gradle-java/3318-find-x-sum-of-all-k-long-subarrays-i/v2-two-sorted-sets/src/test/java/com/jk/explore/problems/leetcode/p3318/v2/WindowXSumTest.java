package com.jk.explore.problems.leetcode.p3318.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WindowXSumTest {

    private final WindowXSum solution = new WindowXSum();

    @Test
    void examples() {
        assertArrayEquals(new int[]{6, 10, 12}, solution.findXSum(new int[]{1, 1, 2, 2, 3, 4, 2, 3}, 6, 2));
        assertArrayEquals(new int[]{11, 15, 15, 15, 12}, solution.findXSum(new int[]{3, 8, 7, 8, 7, 5}, 2, 2));
        assertArrayEquals(new int[]{5}, solution.findXSum(new int[]{5}, 1, 1));
        assertArrayEquals(new int[]{4, 3, 5}, solution.findXSum(new int[]{2, 2, 1, 3, 5}, 3, 1));
    }
}
