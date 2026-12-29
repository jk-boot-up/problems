package com.jk.explore.problems.leetcode.p1406.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StoneGameThreeTest {

    private final StoneGameThree solution = new StoneGameThree();

    @Test
    void examples() {
        assertEquals("Bob", solution.stoneGameIII(new int[]{1, 2, 3, 7}));
        assertEquals("Alice", solution.stoneGameIII(new int[]{1, 2, 3, -9}));
        assertEquals("Tie", solution.stoneGameIII(new int[]{1, 2, 3, 6}));
        assertEquals("Alice", solution.stoneGameIII(new int[]{1, 2, 3, -1, -2, -3, 7}));
    }
}
