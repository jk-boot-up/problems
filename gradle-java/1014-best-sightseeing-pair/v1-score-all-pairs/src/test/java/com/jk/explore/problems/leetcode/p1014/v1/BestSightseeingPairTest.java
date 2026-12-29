package com.jk.explore.problems.leetcode.p1014.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BestSightseeingPairTest {

    private final BestSightseeingPair solution = new BestSightseeingPair();

    @Test
    void examples() {
        assertEquals(11, solution.maxScoreSightseeingPair(new int[]{8, 1, 5, 2, 6}));
        assertEquals(2, solution.maxScoreSightseeingPair(new int[]{1, 2}));
        assertEquals(13, solution.maxScoreSightseeingPair(new int[]{1, 3, 5, 9, 5}));
    }
}
