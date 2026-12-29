package com.jk.explore.problems.leetcode.p0837.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TwentyOneGameTest {

    private final TwentyOneGame solution = new TwentyOneGame();

    @Test
    void examples() {
        assertEquals(1.0, solution.new21Game(10, 1, 10), 1e-5);
        assertEquals(0.6, solution.new21Game(6, 1, 10), 1e-5);
        assertEquals(0.73278, solution.new21Game(21, 17, 10), 1e-5);
        assertEquals(1.0, solution.new21Game(0, 0, 1), 1e-5);
    }
}
