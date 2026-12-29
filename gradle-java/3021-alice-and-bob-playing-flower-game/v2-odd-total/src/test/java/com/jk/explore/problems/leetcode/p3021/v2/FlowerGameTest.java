package com.jk.explore.problems.leetcode.p3021.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FlowerGameTest {

    private final FlowerGame solution = new FlowerGame();

    @Test
    void examples() {
        assertEquals(3L, solution.flowerGame(3, 2));
        assertEquals(0L, solution.flowerGame(1, 1));
        assertEquals(7L, solution.flowerGame(3, 5));
        assertEquals(50000000L, solution.flowerGame(10000, 10000));
    }
}
