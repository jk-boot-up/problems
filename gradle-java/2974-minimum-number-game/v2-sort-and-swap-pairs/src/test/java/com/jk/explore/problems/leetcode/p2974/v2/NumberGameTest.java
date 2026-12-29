package com.jk.explore.problems.leetcode.p2974.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NumberGameTest {

    private final NumberGame solution = new NumberGame();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 2, 5, 4}, solution.numberGame(new int[]{5, 4, 2, 3}));
        assertArrayEquals(new int[]{5, 2}, solution.numberGame(new int[]{2, 5}));
        assertArrayEquals(new int[]{1, 1, 2, 2}, solution.numberGame(new int[]{2, 1, 2, 1}));
    }
}
