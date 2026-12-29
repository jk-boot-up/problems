package com.jk.explore.problems.leetcode.p1049.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LastStoneWeightTest {

    private final LastStoneWeight solution = new LastStoneWeight();

    @Test
    void examples() {
        assertEquals(1, solution.lastStoneWeightII(new int[]{2, 7, 4, 1, 8, 1}));
        assertEquals(5, solution.lastStoneWeightII(new int[]{31, 26, 33, 21, 40}));
        assertEquals(3, solution.lastStoneWeightII(new int[]{3}));
        assertEquals(0, solution.lastStoneWeightII(new int[]{4, 4}));
    }
}
