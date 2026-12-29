package com.jk.explore.problems.leetcode.p1648.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SellColoredBallsTest {

    private final SellColoredBalls solution = new SellColoredBalls();

    @Test
    void examples() {
        assertEquals(14, solution.maxProfit(new int[]{2, 5}, 4));
        assertEquals(19, solution.maxProfit(new int[]{3, 5}, 6));
        assertEquals(110, solution.maxProfit(new int[]{2, 8, 4, 10, 6}, 20));
        assertEquals(21, solution.maxProfit(new int[]{1000000000}, 1000000000));
        assertEquals(373219333, solution.maxProfit(new int[]{497978859, 167261111, 483575207, 591815159}, 836556809));
    }
}
